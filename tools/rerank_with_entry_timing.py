"""Layer an entry-timing penalty/bonus on top of the doc-adjusted score.

Method:
- For each top-15 stock, parse Current Price + 52w High + 52w Low from cached
  screener HTML.
- range_position = (CMP - low) / (high - low)   in [0, 1]
  - 0.0 = at 52w low, 1.0 = at 52w high.
- entry_delta = (0.5 - range_position) * 20
  - At 52w high (range_pos=1.0): delta = -10 (max penalty).
  - At range mid: delta = 0.
  - At 52w low (range_pos=0.0): delta = +10 (max bonus).
  - Capped to [-10, +10].
- entry_adjusted_score = doc_adjusted_score + entry_delta
- Re-rank top 15 by entry_adjusted_score.
- Re-allocate using the same 3 + 9*norm formula clipped [3,12] renormalised to 100.
- Write data/screener_ranked_entry_adjusted.json.
- Update the master report (new section + new table).
- Update each per-stock file: add a "Price-action overlay & entry plan"
  subsection at the top of section 11.

Note: this does NOT change the per-stock final call; it just changes the
RANK and ALLOCATION for "if I want to enter NOW" deployment.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANAL_DIR = ROOT / "analyses"
DATA_DIR = ROOT / "data"
HTML_DIR = DATA_DIR / "screener_pages"
DOC_RANKED = DATA_DIR / "screener_ranked_doc_adjusted.json"
OUT = DATA_DIR / "screener_ranked_entry_adjusted.json"
MASTER = ROOT / "superinvestor_top15.md"


def parse_price_data(html: str) -> dict:
    """Pull current price, 52w high, 52w low from a cached screener page."""
    out: dict[str, float | None] = {"cmp": None, "high_52w": None, "low_52w": None}

    # Current Price
    m = re.search(
        r"Current Price.*?<span class=\"number\">([\d,\.]+)</span>",
        html, flags=re.S,
    )
    if m:
        try:
            out["cmp"] = float(m.group(1).replace(",", ""))
        except ValueError:
            pass

    # High / Low (52-week)
    m = re.search(
        r"High / Low.*?<span class=\"number\">([\d,\.]+)</span>\s*/\s*<span class=\"number\">([\d,\.]+)</span>",
        html, flags=re.S,
    )
    if m:
        try:
            out["high_52w"] = float(m.group(1).replace(",", ""))
            out["low_52w"] = float(m.group(2).replace(",", ""))
        except ValueError:
            pass

    return out


def compute_entry_delta(cmp: float, high: float, low: float) -> tuple[float, float]:
    """Return (range_position [0..1], entry_delta [-10..+10])."""
    if high <= low:
        return (0.5, 0.0)
    rp = (cmp - low) / (high - low)
    rp = max(0.0, min(1.0, rp))
    delta = (0.5 - rp) * 20.0
    delta = max(-10.0, min(10.0, delta))
    return (rp, delta)


def compute_allocation(scores: list[float]) -> list[float]:
    if not scores:
        return []
    smin, smax = min(scores), max(scores)
    if smax > smin:
        norm = [(s - smin) / (smax - smin) for s in scores]
    else:
        norm = [0.5] * len(scores)
    weights = [3 + n * 9 for n in norm]
    wsum = sum(weights)
    weights = [w * 100 / wsum for w in weights]
    weights = [max(3.0, min(12.0, w)) for w in weights]
    wsum = sum(weights)
    weights = [w * 100 / wsum for w in weights]
    return [round(w, 2) for w in weights]


def rerank() -> list[dict]:
    doc = json.loads(DOC_RANKED.read_text(encoding="utf-8"))
    enriched = doc["ranked"]

    for e in enriched:
        ticker = e["ticker"]
        html_path = HTML_DIR / f"{ticker}.html"
        price = parse_price_data(html_path.read_text(encoding="utf-8"))
        cmp_v = price.get("cmp")
        high_v = price.get("high_52w")
        low_v = price.get("low_52w")
        if cmp_v and high_v and low_v:
            rp, delta = compute_entry_delta(cmp_v, high_v, low_v)
            pct_below_high = (high_v - cmp_v) / high_v * 100
            pct_above_low = (cmp_v - low_v) / low_v * 100
        else:
            rp, delta = 0.5, 0.0
            pct_below_high = pct_above_low = None

        e["price"] = price
        e["range_position"] = round(rp, 3)
        e["pct_below_52w_high"] = round(pct_below_high, 1) if pct_below_high is not None else None
        e["pct_above_52w_low"] = round(pct_above_low, 1) if pct_above_low is not None else None
        e["entry_delta"] = round(delta, 2)
        e["entry_adjusted_score"] = round(e["adjusted_score"] + delta, 2)
        e["doc_adjusted_rank"] = e["adjusted_rank"]

    enriched.sort(key=lambda x: x["entry_adjusted_score"], reverse=True)
    allocs = compute_allocation([x["entry_adjusted_score"] for x in enriched])
    for i, (e, w) in enumerate(zip(enriched, allocs), start=1):
        e["entry_adjusted_rank"] = i
        e["allocation_pct_entry"] = w
        e["allocation_inr_lakh_entry"] = w
    return enriched


def tranche_plan(cmp: float, alloc_lakh: float, rp: float) -> list[str]:
    """Generate a 3-tranche staggered-entry plan based on range position."""
    if rp >= 0.85:        # near 52w high
        t1, t2, t3 = 0.30, 0.30, 0.40
        trig2 = f"on a 10% pullback to ~₹{cmp * 0.90:.0f} OR a clean Q4 beat"
        trig3 = f"on a 20% pullback to ~₹{cmp * 0.80:.0f} OR a major positive surprise"
    elif rp >= 0.65:      # upper half of range
        t1, t2, t3 = 0.40, 0.30, 0.30
        trig2 = f"on a 7-10% pullback to ~₹{cmp * 0.92:.0f}"
        trig3 = f"on a 15% pullback to ~₹{cmp * 0.85:.0f} OR positive earnings catalyst"
    elif rp >= 0.40:      # mid range
        t1, t2, t3 = 0.50, 0.30, 0.20
        trig2 = f"on a 5-7% pullback to ~₹{cmp * 0.94:.0f}"
        trig3 = f"on weakness to ~₹{cmp * 0.85:.0f} OR a positive event"
    else:                 # lower half / near 52w low
        t1, t2, t3 = 0.60, 0.25, 0.15
        trig2 = f"on confirmation of stabilisation (1 quarter of QoQ improvement)"
        trig3 = f"on a 15% rally to ~₹{cmp * 1.15:.0f} confirming the bottom"
    return [
        f"- **Tranche 1 ({t1*100:.0f}% = ₹{alloc_lakh*t1:.1f} L):** Buy now @ ~₹{cmp:.0f}.",
        f"- **Tranche 2 ({t2*100:.0f}% = ₹{alloc_lakh*t2:.1f} L):** {trig2}.",
        f"- **Tranche 3 ({t3*100:.0f}% = ₹{alloc_lakh*t3:.1f} L):** {trig3}.",
    ]


def write_index(enriched: list[dict]) -> None:
    payload = {
        "generated_at": "2026-05-07",
        "phase": "entry-timing-adjusted re-ranking layered on doc-adjusted scores",
        "ranked": enriched,
    }
    OUT.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    print(f"\nWrote {OUT}")


def update_per_stock_files(enriched: list[dict]) -> None:
    """Update per-stock file: header + add price-action overlay subsection in section 11."""
    by_ticker = {e["ticker"]: e for e in enriched}
    files = sorted(ANAL_DIR.glob("[0-9][0-9]_*.md"))
    print(f"\nUpdating {len(files)} analysis files (header + price-action overlay)...")
    for f in files:
        m = re.match(r"\d+_(.+)\.md$", f.name)
        if not m:
            continue
        ticker = m.group(1)
        e = by_ticker.get(ticker)
        if not e:
            continue
        md = f.read_text(encoding="utf-8")

        # 1. Update H1
        md = re.sub(
            r"^# #\d+(?:\s+\(was\s+#\d+\))?\s+—\s+",
            f"# #{e['entry_adjusted_rank']} (entry-rank, was doc-rank #{e['doc_adjusted_rank']}, screener-rank #{e['original_rank']}) — ",
            md,
            count=1,
            flags=re.M,
        )

        # 2. Update header line
        cmp_v = e["price"].get("cmp")
        high_v = e["price"].get("high_52w")
        low_v = e["price"].get("low_52w")
        new_header = (
            f"_Entry-adjusted score: **{e['entry_adjusted_score']}/100** "
            f"(doc-adj {e['adjusted_score']}, entry delta {e['entry_delta']:+.1f})"
            f"  •  Entry rank: **#{e['entry_adjusted_rank']}** (doc-rank #{e['doc_adjusted_rank']}, original #{e['original_rank']})"
            f"  •  Allocation: **{e['allocation_pct_entry']:.1f}%** of ₹1 Cr = "
            f"**₹{e['allocation_inr_lakh_entry']:.1f} L**"
            f"  •  Final call: **{e['final_call_doc_adjusted']}**_"
        )
        md = re.sub(
            r"_(Composite|Entry-adjusted) score: \*\*[^_]+_",
            new_header,
            md,
            count=1,
        )

        # 3. Update allocation line in section 12
        md = re.sub(
            r"\*\*Allocation in the ₹1 Cr basket: [\d\.]+% = ₹[\d\.]+ Lakh\*\*",
            f"**Allocation in the ₹1 Cr basket: {e['allocation_pct_entry']:.1f}% = "
            f"₹{e['allocation_inr_lakh_entry']:.1f} Lakh**",
            md,
            count=1,
        )

        # 4. Inject "Price-action overlay & entry plan" subsection at top of section 11
        if cmp_v and high_v and low_v:
            rp_pct = e["range_position"] * 100
            zone = (
                "🔴 NEAR 52W HIGH" if rp_pct >= 85
                else "🟠 UPPER HALF" if rp_pct >= 65
                else "🟡 MID RANGE" if rp_pct >= 40
                else "🟢 LOWER HALF / NEAR LOW"
            )
            tranches = tranche_plan(cmp_v, e["allocation_inr_lakh_entry"], e["range_position"])
            block = [
                "",
                "### 📈 Price-action overlay & staggered-entry plan",
                "",
                f"**As of latest screener pull (2026-05-07):**",
                "",
                "| | Value |",
                "|---|---|",
                f"| Current price | ₹{cmp_v:,.0f} |",
                f"| 52w high / low | ₹{high_v:,.0f} / ₹{low_v:,.0f} |",
                f"| % below 52w high | **{e['pct_below_52w_high']:.1f}%** |",
                f"| % above 52w low | **+{e['pct_above_52w_low']:.1f}%** |",
                f"| Range position | **{rp_pct:.0f}%** ({zone}) |",
                f"| Entry-timing delta | **{e['entry_delta']:+.1f}** |",
                "",
                f"**Staggered entry plan for ₹{e['allocation_inr_lakh_entry']:.1f} L allocation:**",
                "",
                *tranches,
                "",
                f"**Hard stop:** -20% from blended cost (≈ ₹{cmp_v * 0.80:,.0f} if average ≈ ₹{cmp_v:,.0f}). Use -25% on names below 50% range position (more volatility, wider stop).",
                "",
            ]
            block_md = "\n".join(block)
            # Strip any prior price-action overlay block
            md = re.sub(
                r"\n### 📈 Price-action overlay & staggered-entry plan.*?(?=\n### |\n## )",
                "\n",
                md,
                flags=re.S,
            )
            # Insert directly after the section 11 header (or after the agent synthesis if present)
            # Pattern: insert before the first "### " inside section 11 (which is the synthesis or doc header)
            md = re.sub(
                r"(## 11\. Deep dive[^\n]*\n)",
                rf"\1{block_md}\n",
                md,
                count=1,
            )

        f.write_text(md, encoding="utf-8")
        rank_change = e["doc_adjusted_rank"] - e["entry_adjusted_rank"]
        arrow = "UP" if rank_change > 0 else ("DN" if rank_change < 0 else "==")
        rp_pct = e["range_position"] * 100
        print(
            f"  [{ticker:14s}] doc#{e['doc_adjusted_rank']:>2} {arrow} entry#{e['entry_adjusted_rank']:>2}  "
            f"rng-pos {rp_pct:>5.1f}%  delta {e['entry_delta']:>+5.1f}  "
            f"score {e['adjusted_score']:>5.2f} -> {e['entry_adjusted_score']:>5.2f}  "
            f"alloc {e['allocation_pct_entry']:>5.2f}%"
        )


def render_master_appendix(enriched: list[dict]) -> str:
    """Append a 'Phase 5 — entry-timing overlay' section to superinvestor_top15.md."""
    md: list[str] = []
    md.append("")
    md.append("---")
    md.append("")
    md.append("## Phase 5 — entry-timing overlay (\"if I want to enter NOW\" ranking)")
    md.append("")
    md.append("Score deltas applied above were about *thesis strength*. They did NOT factor in *price entry*. For a buyer deploying capital today, distance from 52-week high matters: a stock at ATH carries materially more drawdown risk than the same stock 30% off its high, even if the thesis is identical.")
    md.append("")
    md.append("**Method:** for each stock, compute `range_position = (CMP - 52w_low) / (52w_high - 52w_low)`, then `entry_delta = (0.5 − range_position) × 20`, capped to ±10. Stock at 52w high → −10 (max penalty). Stock at 52w low → +10 (max bonus).")
    md.append("")
    md.append("`entry_adjusted_score = doc_adjusted_score + entry_delta`")
    md.append("")

    md.append("### The entry-timing-adjusted ranked allocation")
    md.append("")
    md.append("| # | doc# | Ticker | CMP | 52w H/L | % below high | Range pos | Entry Δ | Score | Allocation | Call |")
    md.append("|---:|---:|---|---:|---|---:|---:|---:|---:|---:|---|")
    for e in enriched:
        cmp_v = e["price"].get("cmp")
        high_v = e["price"].get("high_52w")
        low_v = e["price"].get("low_52w")
        cmp_s = f"₹{cmp_v:,.0f}" if cmp_v else "—"
        hl_s = f"₹{high_v:,.0f} / ₹{low_v:,.0f}" if high_v and low_v else "—"
        pbh = f"{e['pct_below_52w_high']:.1f}%" if e["pct_below_52w_high"] is not None else "—"
        rp = f"{e['range_position']*100:.0f}%"
        md.append(
            f"| {e['entry_adjusted_rank']} | {e['doc_adjusted_rank']} | "
            f"`{e['ticker']}` | {cmp_s} | {hl_s} | {pbh} | {rp} | "
            f"{e['entry_delta']:+.1f} | "
            f"**{e['entry_adjusted_score']:.2f}** ({e['adjusted_score']:.2f}) | "
            f"**₹{e['allocation_inr_lakh_entry']:.1f} L** | "
            f"**{e['final_call_doc_adjusted']}** |"
        )
    md.append("")

    movers_up = sorted(
        [e for e in enriched if e["doc_adjusted_rank"] > e["entry_adjusted_rank"]],
        key=lambda x: x["doc_adjusted_rank"] - x["entry_adjusted_rank"], reverse=True,
    )[:5]
    movers_down = sorted(
        [e for e in enriched if e["doc_adjusted_rank"] < e["entry_adjusted_rank"]],
        key=lambda x: x["entry_adjusted_rank"] - x["doc_adjusted_rank"], reverse=True,
    )[:5]

    md.append("### How entry-timing changed the ranking")
    md.append("")
    md.append("**Pushed UP (better entry NOW):**")
    for e in movers_up:
        rp_pct = e["range_position"] * 100
        md.append(
            f"- **{e['ticker']}** ({e['company']}): doc#{e['doc_adjusted_rank']} → entry#**{e['entry_adjusted_rank']}** — "
            f"range pos only {rp_pct:.0f}%, {e['pct_below_52w_high']:.1f}% below 52w high → entry delta {e['entry_delta']:+.1f}."
        )
    md.append("")
    md.append("**Pushed DOWN (entering at the high):**")
    for e in movers_down:
        rp_pct = e["range_position"] * 100
        md.append(
            f"- **{e['ticker']}** ({e['company']}): doc#{e['doc_adjusted_rank']} → entry#**{e['entry_adjusted_rank']}** — "
            f"range pos {rp_pct:.0f}%, only {e['pct_below_52w_high']:.1f}% below 52w high → entry delta {e['entry_delta']:+.1f}."
        )
    md.append("")
    md.append("Each per-stock file now contains a **📈 Price-action overlay & staggered-entry plan** subsection at the top of Section 11, with: current price, 52w H/L, range position, entry zone, a 3-tranche entry plan sized by zone, and a hard stop.")
    md.append("")
    md.append("⚠️ This is research, not financial advice.")
    return "\n".join(md)


def main() -> int:
    enriched = rerank()
    write_index(enriched)
    update_per_stock_files(enriched)

    # Append the Phase 5 section to the master report (replace any prior Phase 5)
    master = MASTER.read_text(encoding="utf-8")
    master = re.sub(
        r"\n---\n\n## Phase 5 —.*\Z", "", master, flags=re.S,
    )
    master = master.rstrip() + "\n" + render_master_appendix(enriched) + "\n"
    MASTER.write_text(master, encoding="utf-8")
    print(f"\nAppended Phase 5 section to {MASTER}")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
