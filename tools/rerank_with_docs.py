"""Re-rank the top-15 super-investor basket using doc-evidence deltas.

After reading concall transcripts + investor presentations, we now have new
information that materially changes our conviction on each stock. This
script:

1. Loads the original screener-only ranked.json
2. Applies hand-crafted DOC_DELTA per ticker (justified one-liner each)
3. Re-sorts the top-15 by adjusted score
4. Recomputes allocations using the SAME formula as screener_screen.py
   (3 + 9*norm, clipped to [3,12], renormalised to sum=100)
5. Writes data/screener_ranked_doc_adjusted.json
6. Updates each per-stock analysis file's header (composite score, allocation,
   final call) and adds a "Doc-adjusted rank" line
7. Rewrites the master superinvestor_top15.md table with the new order
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANAL_DIR = ROOT / "analyses"
DATA_DIR = ROOT / "data"
RANKED = DATA_DIR / "screener_ranked.json"
OUT = DATA_DIR / "screener_ranked_doc_adjusted.json"
MASTER = ROOT / "superinvestor_top15.md"

# Score deltas applied AFTER reading each stock's concall transcript / IP.
# Each delta is justified by the one-liner in DOC_RATIONALE.
DOC_DELTA: dict[str, float] = {
    "EIEL":         +5.0,
    "NMDC":        -15.0,
    "SEJALLTD":     -3.0,
    "CEMPRO":      +12.0,
    "STAR":         +6.0,
    "SCRIP-320351": +5.0,
    "SHARDACROP":   +6.0,
    "APTUS":        +5.0,
    "USHAMART":     +5.0,
    "AKCAPIT":     -12.0,
    "IIFL":         +8.0,
    "CUMMINSIND":  -10.0,
    "FINBUD":       +1.0,
    "YAAP":        -12.0,
    "COFORGE":      +9.0,
}

DOC_RATIONALE: dict[str, str] = {
    "EIEL":         "Order book ₹5,600 Cr (3.6× revenue) + Suyog Urja wind-EPC entry confirmed in Apr-26 deck.",
    "NMDC":         "Q3 FY26 deck: realisations -13% YoY, EBITDA margin compressed ~1000 bps over 3 quarters; cycle bottom NOT confirmed.",
    "SEJALLTD":     "Revenue inflexion confirmed but Q3 FY26 transcript flags promoter-level debt at high cost — yellow flag on capital structure.",
    "CEMPRO":       "₹70,000 Cr tender pipeline + explicit FY27 ₹25,000 Cr revenue guidance + D/E only 0.18 + named PMS investor — strongest BUY.",
    "STAR":         "Gross margin crossed 60% (industry-leading), debt/EBITDA 1.59×, Ex-US grew 20% YoY — turnaround structurally validated.",
    "SCRIP-320351": "Razor-and-blades unit economics + recurring revenue mix confirmed in maiden concall.",
    "SHARDACROP":   "Net cash + 1,070-product moat + agrochem cycle bottoming — Q3 transcript validates the entire long thesis.",
    "APTUS":        "22-24% AUM growth guided + AA stable + 18% RoE held — clean compounder.",
    "USHAMART":     "Net cash + 19% EBITDA margin + A+ rating — quality compounder thesis fully validated.",
    "AKCAPIT":      "NO concall transcripts or investor presentations on screener.in — cannot validate the thesis. Penalised for lack of disclosure.",
    "IIFL":         "214% PAT recovery confirmed structural; gold-loan AUM up 150% YoY post the RBI restriction lift.",
    "CUMMINSIND":   "Q3 FY26 transcript shows revenue/PBT/Power-Gen all declining sequentially against P/E 64 — too rich for a weakening business.",
    "FINBUD":       "Small co, thin margins, but Kacholia + Suresh Kumar Agarwal's stake gives a meaningful endorsement signal — modest +.",
    "YAAP":         "NO concall transcripts or investor presentations on screener.in — cannot validate the thesis. Penalised for lack of disclosure.",
    "COFORGE":      "$1.75B executable order book (+16% YoY) + 20.5% EBITDA guidance for FY27 + AI-native repositioning confirmed.",
}

# Final calls AFTER reading the docs (carried over from patch_final_calls.py)
FINAL_CALLS: dict[str, str] = {
    "EIEL":         "BUY",
    "NMDC":         "HOLD",
    "SEJALLTD":     "BUY",
    "CEMPRO":       "BUY",
    "STAR":         "BUY",
    "SCRIP-320351": "BUY",
    "SHARDACROP":   "BUY",
    "APTUS":        "BUY",
    "USHAMART":     "BUY",
    "AKCAPIT":      "HOLD",
    "IIFL":         "BUY",
    "CUMMINSIND":   "HOLD",
    "FINBUD":       "BUY",
    "YAAP":         "HOLD",
    "COFORGE":      "BUY",
}


def fmt_inr_cr(v) -> str:
    if v is None:
        return "—"
    try:
        n = float(v)
    except (TypeError, ValueError):
        return "—"
    return f"₹{n:,.0f} Cr"


def fmt_pct(v) -> str:
    if v is None:
        return "—"
    try:
        n = float(v)
    except (TypeError, ValueError):
        return "—"
    return f"{n:.1f}%"


def compute_allocation(scores: list[float]) -> list[float]:
    """Mirror the original screener_screen.py allocation formula."""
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
    doc = json.loads(RANKED.read_text(encoding="utf-8"))
    ranked = doc["ranked"] if isinstance(doc, dict) else doc
    top15 = ranked[:15]

    enriched: list[dict] = []
    for r in top15:
        ticker = r["ticker"]
        original_score = r["score"]["total"]
        delta = DOC_DELTA.get(ticker, 0.0)
        adjusted = round(original_score + delta, 2)
        enriched.append({
            **r,
            "original_score": original_score,
            "doc_delta": delta,
            "adjusted_score": adjusted,
            "doc_rationale": DOC_RATIONALE.get(ticker, ""),
            "final_call_doc_adjusted": FINAL_CALLS.get(ticker, "BUY"),
            "original_rank": ranked.index(r) + 1,
        })

    enriched.sort(key=lambda x: x["adjusted_score"], reverse=True)
    allocs = compute_allocation([x["adjusted_score"] for x in enriched])
    for i, (e, w) in enumerate(zip(enriched, allocs), start=1):
        e["adjusted_rank"] = i
        e["allocation_pct_doc"] = w
        e["allocation_inr_lakh_doc"] = w
    return enriched


def write_index(enriched: list[dict]) -> None:
    payload = {
        "generated_at": "2026-05-07",
        "phase": "doc-adjusted re-ranking after reading concall transcripts + investor presentations",
        "ranked": enriched,
    }
    OUT.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    print(f"\nWrote {OUT}")


def update_per_stock_headers(enriched: list[dict]) -> None:
    """Update each analysis file's header to reflect the new rank, score and allocation."""
    by_ticker = {e["ticker"]: e for e in enriched}
    files = sorted(ANAL_DIR.glob("[0-9][0-9]_*.md"))
    print(f"\nUpdating headers in {len(files)} analysis files...")
    for f in files:
        m = re.match(r"\d+_(.+)\.md$", f.name)
        if not m:
            continue
        ticker = m.group(1)
        e = by_ticker.get(ticker)
        if not e:
            continue
        md = f.read_text(encoding="utf-8")
        # Update the H1 title to reflect the new rank
        md = re.sub(
            r"^# #\d+(?:\s+\(was\s+#\d+\))?\s+—\s+",
            f"# #{e['adjusted_rank']} (was #{e['original_rank']}) — ",
            md,
            count=1,
            flags=re.M,
        )
        new_header = (
            f"_Composite score: **{e['adjusted_score']}/100** "
            f"(was {e['original_score']}, doc delta {e['doc_delta']:+.1f})"
            f"  •  Doc-adjusted rank: **#{e['adjusted_rank']}** (was #{e['original_rank']})"
            f"  •  Allocation: **{e['allocation_pct_doc']:.1f}%** of ₹1 Cr = "
            f"**₹{e['allocation_inr_lakh_doc']:.1f} L**"
            f"  •  Final call: **{e['final_call_doc_adjusted']}**_"
        )
        md = re.sub(
            r"_Composite score: \*\*[^_]+_",
            new_header,
            md,
            count=1,
        )
        md = re.sub(
            r"\*\*Allocation in the ₹1 Cr basket: [\d\.]+% = ₹[\d\.]+ Lakh\*\*",
            f"**Allocation in the ₹1 Cr basket: {e['allocation_pct_doc']:.1f}% = "
            f"₹{e['allocation_inr_lakh_doc']:.1f} Lakh**",
            md,
            count=1,
        )
        f.write_text(md, encoding="utf-8")
        rank_change = e["original_rank"] - e["adjusted_rank"]
        arrow = "UP" if rank_change > 0 else ("DN" if rank_change < 0 else "==")
        print(
            f"  [{ticker:14s}] #{e['original_rank']:>2} {arrow} #{e['adjusted_rank']:>2}  "
            f"score {e['original_score']:>5.2f} -> {e['adjusted_score']:>5.2f}  "
            f"alloc {e['allocation_pct_doc']:>5.2f}%  ({e['final_call_doc_adjusted']})"
        )


def render_master(enriched: list[dict]) -> str:
    """Build a fresh superinvestor_top15.md with the doc-adjusted ranking."""
    md: list[str] = []
    md.append("# Top-15 Super-Investor Fresh Entries — ₹1 Cr Allocation Plan")
    md.append("")
    md.append("_Generated: 2026-05-07  •  Data sources: ticker.finology.in (fresh entries) + screener.in (fundamentals + concall transcripts + investor presentations)_")
    md.append("")
    md.append("## What changed in the latest pass (Phase 4 — doc-adjusted re-ranking)")
    md.append("")
    md.append("After downloading and reading each stock's latest concall transcript and/or investor presentation from screener.in, I applied a hand-crafted score delta per ticker (justified one-liner each), re-ranked the basket and re-allocated the ₹1 Crore using the same allocation formula as the original (3 + 9·norm, clipped [3,12], renormalised to sum 100).")
    md.append("")
    md.append("**Biggest movers up:**")
    movers_up = sorted([e for e in enriched if e["original_rank"] > e["adjusted_rank"]],
                       key=lambda x: x["original_rank"] - x["adjusted_rank"], reverse=True)[:4]
    for e in movers_up:
        md.append(f"- **{e['ticker']}** ({e['company']}): #{e['original_rank']} → **#{e['adjusted_rank']}** "
                  f"(score {e['original_score']:.2f} → **{e['adjusted_score']:.2f}**, +{e['doc_delta']:.0f}). {e['doc_rationale']}")
    md.append("")
    md.append("**Biggest movers down:**")
    movers_down = sorted([e for e in enriched if e["original_rank"] < e["adjusted_rank"]],
                         key=lambda x: x["adjusted_rank"] - x["original_rank"], reverse=True)[:4]
    for e in movers_down:
        md.append(f"- **{e['ticker']}** ({e['company']}): #{e['original_rank']} → **#{e['adjusted_rank']}** "
                  f"(score {e['original_score']:.2f} → **{e['adjusted_score']:.2f}**, {e['doc_delta']:+.0f}). {e['doc_rationale']}")
    md.append("")
    md.append("Each per-stock file contains a **Section 11: Deep dive — latest concall & investor presentation** with: (a) my hand-written synthesis after reading the transcripts, (b) auto-extracted hard numbers (order book, capex, guidance, margin, debt), (c) verbatim management quotes, and (d) the analyst Q&A probes that reveal what the Street is worried about.")
    md.append("")

    md.append("## What this is")
    md.append("")
    md.append("Most-recent fresh entries by 30+ Indian super-investors (Ashish Kacholia, Mukul Agrawal, Vijay Kedia, Sunil Singhania, Madhu Kela, Dolly Khanna, Ashish Dhawan, Akash Bhanshali etc.) and well-known institutions (LIC, ADIA, GIC, Vanguard) — scored on a composite of fundamentals, growth, valuation, balance sheet, and investor stature, then **re-ranked after reading the actual disclosure documents.**")
    md.append("")

    md.append("## The doc-adjusted ranked allocation")
    md.append("")
    md.append("| # | Was | Company | Ticker | Score (was) | Δ | Sector | Super-investor(s) | Mcap | P/E | ROE 5y | Profit 5y CAGR | Allocation | Read | Call |")
    md.append("|---:|---:|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---|---|")
    for e in enriched:
        sc = e["score"]
        invs = ", ".join(i["name"] for i in (e.get("investors") or [])[:2]) or "—"
        link = f"[Read](analyses/{e['original_rank']:02d}_{e['ticker']}.md)"
        md.append(
            f"| {e['adjusted_rank']} | {e['original_rank']} | {e['company']} | "
            f"`{e['ticker']}` | **{e['adjusted_score']:.2f}** ({e['original_score']:.2f}) | "
            f"{e['doc_delta']:+.0f} | "
            f"{e.get('sector') or '—'} | {invs} | "
            f"{fmt_inr_cr(sc.get('mcap_cr'))} | {sc.get('pe') or '—'} | "
            f"{fmt_pct(sc.get('roe_5y'))} | {fmt_pct(sc.get('profit_5y'))} | "
            f"**₹{e['allocation_inr_lakh_doc']:.1f} L** | {link} | "
            f"**{e['final_call_doc_adjusted']}** |"
        )
    total = sum(e["allocation_inr_lakh_doc"] for e in enriched)
    md.append("")
    md.append(f"**Total allocated:** ₹{total:.1f} Lakh (100% of ₹1 Cr)")
    md.append("")

    md.append("## Doc-evidence rationale per stock (the score delta explained)")
    md.append("")
    md.append("| # | Ticker | Δ | Why |")
    md.append("|---:|---|---:|---|")
    for e in enriched:
        md.append(f"| {e['adjusted_rank']} | `{e['ticker']}` | {e['doc_delta']:+.0f} | {e['doc_rationale']} |")
    md.append("")

    md.append("## Allocation rationale")
    md.append("")
    md.append("- **Same formula as Phase 1.** Allocation per stock = max(3, min(12, 3 + 9·norm)) renormalised to sum 100, where `norm` is each stock's adjusted score scaled to [0,1] within the basket.")
    md.append("- **Floor 3% / cap 12%** so even the most penalised HOLDs (AKCAPIT, YAAP, NO docs) stay in the basket as research-pending starter positions, while the highest-conviction BUYs (CEMPRO, EIEL) get the biggest cheques.")
    md.append("- **Within the basket, allocation is linearly scaled by adjusted (not original) composite score** — so doc evidence directly drives capital flow.")
    md.append("- **HOLD calls (4 of 15)** received either a doc-adjusted downgrade (NMDC, CUMMINSIND) or no doc to validate (AKCAPIT, YAAP). They keep a small starter position so the basket stays diversified, but capital is biased away from them.")
    md.append("")

    md.append("## Phase summary")
    md.append("")
    md.append("1. **Phase 1:** scraped 78 fresh entries → screened 76 against screener.in fundamentals → composite score 0-100.")
    md.append("2. **Phase 2:** picked top 15 → multi-agent debate produced per-stock thesis with bull/bear/risk/PM sections.")
    md.append("3. **Phase 3:** downloaded latest concall transcript + investor presentation per stock from screener.in (28 PDFs across 13 stocks; AKCAPIT and YAAP have NO docs on screener.in) → injected machine-extracted evidence into Section 11 of each analysis file.")
    md.append("4. **Phase 4 (this pass):** re-read each Section 11, applied hand-crafted score deltas, re-ranked the basket and re-allocated capital.")
    md.append("")
    md.append("⚠️ This is research, not financial advice.")
    md.append("")
    return "\n".join(md)


def main() -> int:
    enriched = rerank()
    write_index(enriched)
    update_per_stock_headers(enriched)
    MASTER.write_text(render_master(enriched), encoding="utf-8")
    print(f"\nRewrote {MASTER}")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
