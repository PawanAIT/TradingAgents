"""
Step D.1 - plan parallel deep-dive batches.

Splits the universe into N batches via round-robin interleaving on composite
score so each batch has roughly the same difficulty distribution.

Output: data/<universe>_batches/batch_<idx>.json + dispatch.md

Each batch JSON includes for every stock:
  rank, ticker, name, sector, mcap_cr, score_total, fno fields, doc dir,
  cached page path - everything a subagent needs to do its work without
  any further computation.

Usage:
    python -m tools.plan_deepdive_batches \\
        --in data/nifty50_ranked.json \\
        --batches 4 \\
        --out-dir data/nifty50_batches \\
        --analyses-dir analyses_topmcap
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def interleave_batches(rows: list[dict], n: int) -> list[list[dict]]:
    """Round-robin distribute sorted rows into n batches."""
    batches: list[list[dict]] = [[] for _ in range(n)]
    for i, row in enumerate(rows):
        batches[i % n].append(row)
    return batches


def slim_row(rank: int, row: dict, analyses_dir: str, rank_offset: int = 0,
             pad: int = 2) -> dict:
    """Project the universe row down to fields a subagent needs.

    rank_offset: added to rank for the on-disk file name (so a 250-stock run
    can land at ranks 51..300 alongside existing 01..50 from a Nifty50 run).
    pad: zero-padding width for the rank in the file name (use 3 if ranks > 99).
    """
    comp = row.get("score_components", {})
    cls = row.get("screener_classification", {})
    file_rank = rank + rank_offset
    fmt = f"{{:0{pad}d}}"
    rank_str = fmt.format(file_rank)
    return {
        "rank": rank,
        "rank_filename": file_rank,
        "ticker": row["ticker"],
        "name": row["name"],
        "sector": row.get("sector") or cls.get("Sector"),
        "industry": cls.get("Industry"),
        "mcap_cr": row.get("mcap_cr"),
        "score_total": row.get("score_total"),
        "score_components": {
            k: v.get("pts") if isinstance(v, dict) else v
            for k, v in comp.items()
        },
        "fno_eligible": row.get("fno_eligible"),
        "fno_symbol": row.get("fno_symbol"),
        "lot_size_current": row.get("lot_size_current"),
        "lot_size_next": row.get("lot_size_next"),
        "fno_expiry_current": row.get("fno_expiry_current"),
        "fno_expiry_next": row.get("fno_expiry_next"),
        "last_close_screener": row.get("last_close_screener"),
        "contract_value_inr": row.get("contract_value_inr"),
        "est_margin_inr": row.get("est_margin_inr"),
        "screener_html": f"data/screener_pages/{row['ticker']}.html",
        "docs_dir": f"data/docs/{row['ticker']}",
        "output_md": f"{analyses_dir}/{rank_str}_{row['ticker']}.md",
        "screener_url": row.get("screener_url"),
        "pros": row.get("pros", []),
        "cons": row.get("cons", []),
        "shareholding": row.get("shareholding", {}),
        "top_ratios_raw": row.get("top_ratios_raw", {}),
        "latest_quarter": row.get("latest_quarter", {}),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", required=True)
    ap.add_argument("--batches", type=int, default=4)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--analyses-dir", required=True)
    ap.add_argument("--rank-offset", type=int, default=0,
                    help="Offset added to internal rank for the on-disk file "
                         "name (e.g. 50 to write files starting at 051_*.md "
                         "alongside an existing Nifty50 01..50 set)")
    ap.add_argument("--rank-pad", type=int, default=2,
                    help="Zero-pad width for rank in file names (use 3 if any "
                         "rank can exceed 99)")
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    Path(args.analyses_dir).mkdir(parents=True, exist_ok=True)

    rows = json.loads(Path(args.in_path).read_text(encoding="utf-8"))
    rows.sort(key=lambda r: r.get("score_total", 0), reverse=True)
    print(f"[D.1] universe size: {len(rows)} stocks")
    if args.rank_offset:
        print(f"[D.1] rank-offset: +{args.rank_offset}  pad: {args.rank_pad}")

    # Slim rows + assign final ranks (1..N) BEFORE batch splitting
    slimmed = [slim_row(i + 1, r, args.analyses_dir,
                        rank_offset=args.rank_offset, pad=args.rank_pad)
               for i, r in enumerate(rows)]

    batches = interleave_batches(slimmed, args.batches)
    for i, b in enumerate(batches, 1):
        # Sort within batch ascending by rank for predictable dispatch order
        b.sort(key=lambda r: r["rank"])
        out = out_dir / f"batch_{i}.json"
        out.write_text(json.dumps({
            "batch_id": i,
            "n_total_batches": args.batches,
            "n_stocks": len(b),
            "stocks": b,
        }, indent=2), encoding="utf-8")
        ranks = [r["rank"] for r in b]
        print(f"  batch {i}: {len(b)} stocks  ranks={ranks}")

    # Dispatch summary
    fno_total = sum(1 for s in slimmed if s.get("fno_eligible"))
    fno_pct = fno_total / max(len(slimmed), 1) * 100
    if fno_total == len(slimmed):
        fno_note = ("Section 13 + 14 are MANDATORY for every stock in your "
                    "batch (100% F&O eligible).")
    else:
        fno_note = (f"Section 13 + 14 are MANDATORY ONLY for stocks with "
                    f"`fno_eligible == true` in the batch JSON "
                    f"({fno_total}/{len(slimmed)} = {fno_pct:.0f}% of this "
                    f"universe). For non-F&O stocks, write a one-line "
                    f"section 13 saying 'Not F&O eligible' and skip section 14.")
    dispatch_md = [
        f"# Deep-dive dispatch plan - {args.batches} batches",
        "",
        f"_Universe: {len(rows)} stocks._  ",
        f"_Output dir: `{args.analyses_dir}/`_  ",
        f"_Batch files: `{out_dir}/batch_*.json`_",
        "",
        "## Subagent contract (each of the parallel agents must follow this)",
        "",
        "1. Read AGENTS.md (esp. 'When the user asks for a top-N-by-market-cap "
        "basket scan' section) for the per-stock analysis schema (sections 1-14).",
        "2. Read `analyses/01_EIEL.md` as the canonical layout reference for "
        "sections 1-12.",
        "3. Read `analyses/17_KALYANKJIL.md` as the canonical layout reference "
        "for sections 13 (F&O instrument card) + 14 (cash-vs-futures decision).",
        "4. For EACH stock in your batch JSON:",
        "   - Read `data/screener_pages/<TICKER>.html` and `data/docs/<TICKER>/`.",
        "   - Write `<output_md>` (path is already in the batch JSON).",
        "   - Use the score_components dict to highlight strongest + weakest pillars.",
        f"   - {fno_note}",
        "   - Every analysis must end with `FINAL TRANSACTION PROPOSAL: **BUY/HOLD/SELL**`.",
        "5. **NO NETWORK ACCESS** - read only from local cache. If a doc is missing, "
        "say so and proceed.",
        "6. Persist as you go - finish + write each MD before starting the next.",
        "",
        "## Batches",
        "",
    ]
    for i in range(args.batches):
        bp = out_dir / f"batch_{i+1}.json"
        b = json.loads(bp.read_text(encoding="utf-8"))
        tickers = [s["ticker"] for s in b["stocks"]]
        dispatch_md.append(f"- **Batch {i+1}** ({b['n_stocks']} stocks): `{bp}`  ")
        dispatch_md.append(f"  Tickers: {', '.join(tickers)}")
    (out_dir / "dispatch.md").write_text("\n".join(dispatch_md), encoding="utf-8")
    print(f"\n[D.1] DONE: wrote {args.batches} batches + dispatch.md to {out_dir}")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
