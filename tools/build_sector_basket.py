"""
Step 8 of the sector-driven basket pipeline.

For each of the picked top-N sectors (from rank_sectors.py output), select
the best 3-4 stocks using a composite score:

    composite = quick * 0.50 + doc_delta * 0.20 + geo_mult * 15.0 + tech * 0.15

Subject to:
  - F&O constraint: >=3 of 4 picks per sector must be F&O-eligible (unless
    the sector is intrinsically cash-heavy in which case the per-sector
    --min-fno overrides).
  - Cash-only allowed when its composite is materially higher (>5 pts) than
    the best F&O alternative in the sector.
  - No single stock >6% of total basket weight.
  - Allocation: 3% floor / 12% cap, score-weighted then renormalised to 100%.

Inputs:
  --sector-rank   data/sector_rank_202605.json
  --ranked        data/top500_ranked_doc_adjusted.json (or _ranked.json
                  if doc-adjusted not yet built)
  --regime        data/regime_card_202605.json
  --analyses-dir  analyses_topmcap (used to validate that each pick has a
                  deep-dive MD on disk; flag those that don't)
  --capital-inr   1_00_00_000 (default ₹1 Cr)
  --per-sector    4
  --out-md        sector_basket_202605.md
  --out-json      data/sector_basket_202605.json

The output MD groups the basket by sector, then provides a master
allocation table sorted by allocation descending, and a watch-list.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def fmt_lakh(v: float) -> str:
    """Format ₹ value as Indian comma lakh-style."""
    if v >= 1_00_00_000:
        return f"₹{v/1_00_00_000:,.2f} Cr"
    if v >= 1_00_000:
        return f"₹{v/1_00_000:,.2f} L"
    return f"₹{v:,.0f}"


def composite_for(stock: dict, geo_mult: float) -> float:
    """Composite score formula per AGENTS.md sector pipeline."""
    quick = stock.get("composite_score") or stock.get("score") or 0
    doc_delta = stock.get("doc_score_delta") or 0
    tech = stock.get("tech_setup_score") or 0
    return round(quick * 0.50 + doc_delta * 0.20 +
                 geo_mult * 15.0 + tech * 0.15, 2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sector-rank", required=True)
    ap.add_argument("--ranked", required=True)
    ap.add_argument("--regime", default="data/regime_card_202605.json")
    ap.add_argument("--analyses-dir", default="analyses_topmcap")
    ap.add_argument("--capital-inr", type=float, default=1_00_00_000)
    ap.add_argument("--per-sector", type=int, default=4)
    ap.add_argument("--min-fno", type=int, default=3,
                    help="Min number of F&O picks per sector (out of per-sector).")
    ap.add_argument("--max-stock-pct", type=float, default=6.0,
                    help="Max allocation pct per single stock.")
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--out-json", required=True)
    args = ap.parse_args()

    sec_rank = json.loads(Path(args.sector_rank).read_text(encoding="utf-8"))
    ranked = json.loads(Path(args.ranked).read_text(encoding="utf-8"))
    regime = json.loads(Path(args.regime).read_text(encoding="utf-8"))
    geo_map = {s["sector"]: s["multiplier"] for s in regime["sectors"]}

    # Need the fine_sector_for() helper from rank_sectors.py
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from rank_sectors import fine_sector_for, FINE_OVERRIDES, COARSE_TO_FINE  # noqa: F401

    # Index ranked by ticker for quick lookup
    by_tkr = {r["ticker"]: r for r in ranked}

    # For each picked sector, gather all stocks belonging to it
    sector_buckets: dict[str, list[dict]] = {}
    for r in ranked:
        coarse = r.get("sector") or r.get("industry") or "Diversified"
        fine = fine_sector_for(r["ticker"], coarse)
        sector_buckets.setdefault(fine, []).append(r)

    picks_by_sector: dict[str, list[dict]] = {}
    for sec in sec_rank["picked"]:
        fine = sec["fine_sector"]
        geo = geo_map.get(fine, 1.0)
        candidates = sector_buckets.get(fine, [])
        # Decorate every candidate with the composite
        scored = []
        for c in candidates:
            comp = composite_for(c, geo)
            row = dict(c)
            row["sector_pipeline_composite"] = comp
            row["fine_sector"] = fine
            scored.append(row)
        scored.sort(key=lambda x: x["sector_pipeline_composite"], reverse=True)

        # F&O preference: take top N where >=min_fno are F&O
        fno_picks = [s for s in scored if s.get("fno_eligible")]
        cash_picks = [s for s in scored if not s.get("fno_eligible")]
        chosen: list[dict] = []
        # Greedy: fill F&O slots first
        fno_quota = max(args.min_fno, args.per_sector - 1)
        for s in fno_picks[: min(fno_quota, args.per_sector)]:
            chosen.append(s)
        # Remaining slots: allow cash if composite materially higher
        remaining_slots = args.per_sector - len(chosen)
        if remaining_slots > 0:
            # Threshold = best remaining F&O composite + 5
            best_remaining_fno = fno_picks[len(chosen):]
            threshold = (best_remaining_fno[0]["sector_pipeline_composite"] + 5
                         if best_remaining_fno else 0)
            extras = []
            for c in cash_picks:
                if c["sector_pipeline_composite"] >= threshold:
                    extras.append(c)
                if len(extras) >= remaining_slots:
                    break
            chosen.extend(extras)
            # Top up remaining F&O if still slots open
            for s in best_remaining_fno:
                if len(chosen) >= args.per_sector:
                    break
                if s not in chosen:
                    chosen.append(s)
        # Final sort within sector
        chosen.sort(key=lambda x: x["sector_pipeline_composite"], reverse=True)
        picks_by_sector[fine] = chosen[: args.per_sector]

    # Check deep-dive MD existence
    analyses_dir = REPO / args.analyses_dir
    md_files = {p.stem.split("_", 1)[-1] if "_" in p.stem else p.stem: p
                for p in analyses_dir.glob("*.md")}
    md_lookup: dict[str, Path] = {}
    for p in analyses_dir.glob("*.md"):
        parts = p.stem.split("_", 1)
        if len(parts) == 2:
            md_lookup[parts[1]] = p
        else:
            md_lookup[p.stem] = p

    # Assign allocations: score-weighted with 3% floor / max-stock-pct cap
    flat = []
    for sec, picks in picks_by_sector.items():
        for p in picks:
            flat.append(p)
    if not flat:
        sys.exit("No picks generated")

    scores = [p["sector_pipeline_composite"] for p in flat]
    smin, smax = min(scores), max(scores)
    span = max(smax - smin, 1.0)
    floor_pct, cap_pct = 3.0, args.max_stock_pct
    raw_pct = [floor_pct + (cap_pct - floor_pct) * (s - smin) / span
               for s in scores]
    # Renormalise to 100
    total = sum(raw_pct)
    norm_pct = [round(p * 100.0 / total, 2) for p in raw_pct]
    # Apply cap (re-clip + renormalise once)
    norm_pct = [min(p, cap_pct) for p in norm_pct]
    total = sum(norm_pct)
    norm_pct = [round(p * 100.0 / total, 2) for p in norm_pct]
    for p, pct in zip(flat, norm_pct):
        p["alloc_pct"] = pct
        p["alloc_inr"] = round(args.capital_inr * pct / 100.0)
        md = md_lookup.get(p["ticker"])
        p["analysis_md"] = str(md.relative_to(REPO)).replace("\\", "/") if md else None

    # Write JSON
    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(
        json.dumps({"capital_inr": args.capital_inr,
                    "per_sector": args.per_sector,
                    "picks_by_sector": picks_by_sector,
                    "flat": flat}, indent=2, default=str),
        encoding="utf-8",
    )

    # Write MD
    md_out: list[str] = []
    md_out.append("# Sector-Driven Basket — 23 May 2026\n")
    md_out.append(f"**Capital deployed:** {fmt_lakh(args.capital_inr)}  "
                  f"**Per-sector:** {args.per_sector}  "
                  f"**F&O floor:** {args.min_fno}/{args.per_sector}  "
                  f"**Max single stock:** {args.max_stock_pct}%\n")
    md_out.append("**Composite formula:** "
                  "`quick*0.50 + doc_delta*0.20 + geo*15 + tech*0.15`\n")
    md_out.append("\n## Executive summary\n")
    md_out.append("| Sector | Geo× | Picks | Alloc % | Top pick |")
    md_out.append("|---|---:|---:|---:|---|")
    sec_total = {}
    for sec, picks in picks_by_sector.items():
        sec_total[sec] = sum(p["alloc_pct"] for p in picks)
    for sec_name in sorted(picks_by_sector.keys(),
                           key=lambda s: -sec_total[s]):
        picks = picks_by_sector[sec_name]
        top = picks[0]["ticker"] if picks else "-"
        geo = geo_map.get(sec_name, 1.0)
        md_out.append(f"| **{sec_name}** | {geo:.2f} | {len(picks)} | "
                      f"{sec_total[sec_name]:.2f}% | {top} |")
    md_out.append(f"| **TOTAL** | | **{sum(len(p) for p in picks_by_sector.values())}** | "
                  f"**100.00%** | |")

    md_out.append("\n## Per-sector picks\n")
    for sec_name, picks in sorted(picks_by_sector.items(),
                                  key=lambda kv: -sec_total[kv[0]]):
        geo = geo_map.get(sec_name, 1.0)
        thesis = next((s["thesis"] for s in regime["sectors"]
                       if s["sector"] == sec_name), "")
        md_out.append(f"\n### {sec_name}  (geo× {geo:.2f})\n")
        md_out.append(f"> {thesis}\n")
        md_out.append("| # | Ticker | Name | Quick | Geo× | Composite | "
                      "F&O | Alloc % | Alloc ₹ | Analysis |")
        md_out.append("|---:|---|---|---:|---:|---:|:---:|---:|---:|---|")
        for i, p in enumerate(picks, 1):
            quick = p.get("composite_score") or p.get("score") or 0
            fno = "✓" if p.get("fno_eligible") else "—"
            md_link = (f"[md]({p['analysis_md']})" if p.get("analysis_md")
                       else "**MISSING**")
            md_out.append(
                f"| {i} | **{p['ticker']}** | {p.get('name','')[:40]} | "
                f"{quick:.1f} | {geo:.2f} | "
                f"**{p['sector_pipeline_composite']:.1f}** | {fno} | "
                f"{p['alloc_pct']:.2f}% | {fmt_lakh(p['alloc_inr'])} | "
                f"{md_link} |"
            )

    md_out.append("\n## Master allocation table (sorted by alloc desc)\n")
    md_out.append("| # | Sector | Ticker | Name | F&O | Composite | "
                  "Alloc % | Alloc ₹ |")
    md_out.append("|---:|---|---|---|:---:|---:|---:|---:|")
    flat_sorted = sorted(flat, key=lambda x: -x["alloc_pct"])
    for i, p in enumerate(flat_sorted, 1):
        fno = "✓" if p.get("fno_eligible") else "—"
        md_out.append(
            f"| {i} | {p['fine_sector']} | **{p['ticker']}** | "
            f"{p.get('name','')[:35]} | {fno} | "
            f"{p['sector_pipeline_composite']:.1f} | "
            f"{p['alloc_pct']:.2f}% | {fmt_lakh(p['alloc_inr'])} |"
        )

    md_out.append("\n## Watch list (next-tier in each sector)\n")
    md_out.append("Stocks that JUST missed the cut, by sector:\n")
    for sec_name, picks in sorted(picks_by_sector.items()):
        bucket = sector_buckets.get(sec_name, [])
        picked_tkrs = {p["ticker"] for p in picks}
        # Re-score so we can sort the remaining
        watch = []
        geo = geo_map.get(sec_name, 1.0)
        for c in bucket:
            if c["ticker"] in picked_tkrs:
                continue
            comp = composite_for(c, geo)
            watch.append((c, comp))
        watch.sort(key=lambda x: -x[1])
        if not watch:
            continue
        wnames = ", ".join(f"{w[0]['ticker']} ({w[1]:.1f})"
                           for w in watch[:5])
        md_out.append(f"- **{sec_name}**: {wnames}")

    md_out.append("\n## Re-evaluation triggers\n")
    md_out.append("- Hormuz fully closed / Brent >$130: defence/upstream +0.05; "
                  "OMC further down")
    md_out.append("- US-India deal renegotiated upward (>15%): IT services "
                  "downgrade further")
    md_out.append("- Monsoon revision >100% LPA: FMCG-rural / Agrochem upgrade")
    md_out.append("- Pharma price-control rhetoric from FDA / DPCO: pharma "
                  "multiplier reduces to 1.10")
    md_out.append("- Hospital sector regulatory shock (CGHS pricing): "
                  "Hospitals/Diagnostics multiplier reduces to 1.05\n")
    md_out.append("*Research, not financial advice.*\n")

    Path(args.out_md).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_md).write_text("\n".join(md_out), encoding="utf-8")

    print(f"[8] Picked {sum(len(p) for p in picks_by_sector.values())} stocks "
          f"across {len(picks_by_sector)} sectors")
    print(f"[8] Wrote {args.out_md} and {args.out_json}")
    missing = [p["ticker"] for p in flat if not p.get("analysis_md")]
    if missing:
        print(f"[8] [WARN] {len(missing)} picks have no deep-dive MD: {missing}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
