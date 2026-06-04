"""
Steps E/F/G - apply doc-adjusted re-ranking and write the two final reports.

Inputs:
  data/<universe>_ranked.json       (output of Step B)
  data/<universe>_verdicts.json     (output of Step D.4)

Doc-adjustment formula:
  doc_delta = +5 if verdict == BUY, 0 if HOLD, -10 if SELL
  adjusted_score = score_total + doc_delta

Allocation formula (for top-15):
  norm = (score - min_in_top15) / (max - min)
  weight = clip(3 + 9*norm, 3, 12)
  allocation = weight / sum(weights) * capital

Outputs:
  <universe_short>_fno_top.md       FUTURES master (top 15 F&O by adjusted score)
  <universe_short>_cash_top.md      CASH master (top 15 by adjusted score, F&O+cash mixed)

Usage:
    python -m tools.write_final_topmcap_reports \\
        --ranked data/nifty50_ranked.json \\
        --verdicts data/nifty50_verdicts.json \\
        --analyses-dir analyses_topmcap \\
        --fno-out nifty50_fno_top.md \\
        --cash-out nifty50_cash_top.md \\
        --capital 10000000 \\
        --top 15
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime

DOC_DELTA = {"BUY": 5, "HOLD": 0, "SELL": -10, "?": -5}


def call_for(score: float) -> str:
    if score >= 65:
        return "BUY"
    if score >= 50:
        return "HOLD"
    return "AVOID"


def call_emoji(c: str) -> str:
    return {"BUY": "[B]", "HOLD": "[H]", "AVOID": "[X]"}.get(c, "")


def fmt_inr(x):
    if x is None:
        return "-"
    return f"{x:,.0f}"


def fmt_lakh(x):
    if x is None:
        return "-"
    return f"Rs.{x / 1e5:,.2f}L"


def compute_allocations(rows: list[dict], capital: float) -> None:
    """Mutates rows: adds 'weight' and 'alloc_inr' fields for the top-N slice."""
    if not rows:
        return
    scores = [r["adj_score"] for r in rows]
    lo, hi = min(scores), max(scores)
    span = max(hi - lo, 1e-6)
    weights = [3 + 9 * ((s - lo) / span) for s in scores]
    weights = [max(3, min(12, w)) for w in weights]
    total_w = sum(weights)
    for r, w in zip(rows, weights):
        r["weight"] = w
        r["alloc_inr"] = w / total_w * capital


def merge(ranked: list[dict], verdicts: list[dict]) -> list[dict]:
    """Join verdicts into ranked rows by ticker. Compute adj_score."""
    v_by_ticker = {v["ticker"]: v for v in verdicts}
    out = []
    for r in ranked:
        v = v_by_ticker.get(r["ticker"], {})
        verdict = v.get("verdict", "?")
        delta = DOC_DELTA.get(verdict, 0)
        adj = (r.get("score_total") or 0) + delta
        out.append({**r,
                    "verdict": verdict,
                    "doc_delta": delta,
                    "adj_score": adj,
                    "deepdive_path": v.get("file")})
    out.sort(key=lambda r: (r["adj_score"], r.get("score_total") or 0), reverse=True)
    return out


def write_fno_report(rows: list[dict], out_path: Path, capital: float, top: int,
                     analyses_dir: str) -> None:
    fno_rows = [r for r in rows if r.get("fno_eligible")]
    top_n = fno_rows[:top]
    compute_allocations(top_n, capital)

    capital_lakh = capital / 1e5
    lines = [
        "# Nifty50 - F&O Top {} Final Basket".format(top),
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_  ",
        f"_Universe: {len(rows)} Nifty50 stocks ({len(fno_rows)} F&O eligible)._  ",
        f"_Capital base: Rs.{capital_lakh:,.0f} Lakh (Rs.{capital/1e7:.2f} Cr)._",
        "",
        "## How this list was built",
        "",
        "1. **Step A**: built the Nifty50 universe from NSE archives.",
        "2. **Step A.5**: enriched every stock with its F&O lot size and "
        "estimated 1-lot contract value/margin (from NSE F&O master CSV).",
        "3. **Step B**: composite-scored every stock on 8 pillars (Growth, "
        "Quality, Valuation, Balance sheet, Institutional, Promoter, Momentum, "
        "F&O tradeability) - 100-pt scale.",
        "4. **Step C.5**: pre-fetched concalls + investor presentations + "
        "quarterly result PDFs (115 documents) so subagents could read them locally.",
        "5. **Step D**: 4 parallel subagents wrote a 14-section deep-dive analysis "
        "for each stock (network-locked, ~10 min wall clock).",
        "6. **Step E**: applied doc-adjusted score - **BUY +5, HOLD 0, SELL -10** "
        "based on each subagent's FINAL TRANSACTION PROPOSAL.",
        "7. **Step G** (this file): top 15 F&O-eligible by adjusted score, "
        "with allocation, lot count, and per-stock margin requirement.",
        "",
        "## Allocation table - the futures trader's working document",
        "",
        "| # | Ticker | Name | Sector | Mcap (Cr) | Base | D | Adj | Call | Alloc | Lot | Cv | Margin/lot | # Lots | Margin used | Link |",
        "|---:|---|---|---|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    total_alloc = 0.0
    total_margin = 0.0
    n_executable = 0
    for i, r in enumerate(top_n, 1):
        sector = (r.get("sector") or r.get("screener_classification", {}).get("Sector") or "-")[:20]
        margin = r.get("est_margin_inr") or 0
        n_lots = int(r["alloc_inr"] // margin) if margin else 0
        lot_too_big = (margin > r["alloc_inr"])
        flag = " (1 lot > alloc!)" if lot_too_big else ""
        margin_used = n_lots * margin
        total_alloc += r["alloc_inr"]
        total_margin += margin_used
        if n_lots > 0:
            n_executable += 1
        cv = r.get("contract_value_inr") or 0
        c = call_for(r["adj_score"])
        link = f"[md]({r.get('deepdive_path', '')})" if r.get("deepdive_path") else "-"
        lines.append(
            f"| {i} | `{r['ticker']}` | {r['name'][:25]} | {sector} "
            f"| {fmt_inr(r.get('mcap_cr'))} | {(r.get('score_total') or 0):.1f} "
            f"| {r['doc_delta']:+d} | {r['adj_score']:.1f} | {c}{call_emoji(c)} "
            f"| {fmt_lakh(r['alloc_inr'])} | {r.get('lot_size_current') or '-'} "
            f"| {fmt_lakh(cv)} | {fmt_lakh(margin)} | {n_lots}{flag} "
            f"| {fmt_lakh(margin_used)} | {link} |"
        )
    lines += [
        "",
        f"**Summary:**  ",
        f"- Total allocation deployed: {fmt_lakh(total_alloc)} of {fmt_lakh(capital)}  ",
        f"- Total estimated initial margin if executed at 1 lot per allocation: {fmt_lakh(total_margin)}  ",
        f"- Executable positions (>= 1 lot affordable): {n_executable}/{len(top_n)}  ",
        f"- Names where 1 lot already exceeds the basket allocation: see '(1 lot > alloc!)' flags above",
        "",
        "## Reading the columns",
        "",
        "- **Base**: composite score (0-100) from 8-pillar quick scoring (Step B)",
        "- **D**: doc-evidence delta (+5 BUY, 0 HOLD, -10 SELL) from the subagent's final call",
        "- **Adj**: Base + D - the score this list is sorted by",
        "- **Call**: BUY (>=65), HOLD (50-65), AVOID (<50)",
        "- **Alloc**: rupee allocation from the basket (formula: 3 + 9*norm, clipped [3,12], renormalised to 100)",
        "- **Lot**: NSE futures lot size for current expiry",
        "- **Cv**: 1-lot contract value at last screener close",
        "- **Margin/lot**: estimated initial margin (~20% of contract, SPAN+Exposure rule of thumb)",
        "- **# Lots**: floor(Alloc / Margin/lot) - how many lots the basket allocation supports",
        "- **Margin used**: # Lots * Margin/lot - actual capital tied up if executed",
        "",
        "## Movers (doc-adjusted re-ranking)",
        "",
        "| Direction | Ticker | Base -> Adj | Reason |",
        "|---|---|---|---|",
    ]
    movers_up = sorted([r for r in top_n if r["doc_delta"] > 0],
                       key=lambda r: r["doc_delta"], reverse=True)[:5]
    movers_down = sorted([r for r in fno_rows if r["doc_delta"] < 0],
                         key=lambda r: r["doc_delta"])[:5]
    for r in movers_up:
        lines.append(f"| UP | `{r['ticker']}` | "
                     f"{(r.get('score_total') or 0):.1f} -> {r['adj_score']:.1f} | "
                     f"Subagent verdict: {r['verdict']} after reading docs |")
    for r in movers_down:
        lines.append(f"| DOWN | `{r['ticker']}` | "
                     f"{(r.get('score_total') or 0):.1f} -> {r['adj_score']:.1f} | "
                     f"Subagent verdict: {r['verdict']} after reading docs |")

    lines += [
        "",
        "## Notes",
        "",
        "- This is research, **not** financial advice.",
        "- All Nifty50 stocks are F&O-eligible by index inclusion criteria.",
        "- Live futures basis / open interest / IV were not available in the local cache "
        "(NSE quote-derivative API requires a session bootstrap that is deferred to "
        "Step E enrichment in production runs). The lot size and contract value here "
        "are accurate as of the F&O master CSV download date.",
    ]
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[G] wrote {out_path}  ({len(top_n)} F&O rows, total alloc Rs.{total_alloc/1e5:,.2f}L)")


def write_cash_report(rows: list[dict], out_path: Path, capital: float, top: int) -> None:
    top_n = rows[:top]
    compute_allocations(top_n, capital)

    capital_lakh = capital / 1e5
    lines = [
        f"# Nifty50 - Cash Top {top} Final Basket",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_  ",
        f"_Universe: {len(rows)} Nifty50 stocks (mixed F&O + cash-only by quality)._  ",
        f"_Capital base: Rs.{capital_lakh:,.0f} Lakh (Rs.{capital/1e7:.2f} Cr)._",
        "",
        "## How this list was built",
        "",
        "Same Steps A through E as the F&O sibling file, but here we DON'T "
        "filter to F&O-eligible names. This is the **cash investor's view** - "
        "ranked purely on quality. (For Nifty50 the F&O subset is the universe, "
        "so this list will substantially overlap with the F&O list. Once we scale "
        "to top-250-by-mcap, the cash list will surface high-quality non-F&O "
        "names that the F&O list misses.)",
        "",
        "## Allocation table - the cash investor's working document",
        "",
        "| # | Ticker | Name | Sector | Mcap (Cr) | Base | D | Adj | Call | Alloc | F&O? | Link |",
        "|---:|---|---|---|---:|---:|---:|---:|:---:|---:|:---:|---|",
    ]
    total_alloc = 0.0
    for i, r in enumerate(top_n, 1):
        sector = (r.get("sector") or r.get("screener_classification", {}).get("Sector") or "-")[:25]
        c = call_for(r["adj_score"])
        link = f"[md]({r.get('deepdive_path', '')})" if r.get("deepdive_path") else "-"
        fno = "Y" if r.get("fno_eligible") else "N"
        total_alloc += r["alloc_inr"]
        lines.append(
            f"| {i} | `{r['ticker']}` | {r['name'][:30]} | {sector} "
            f"| {fmt_inr(r.get('mcap_cr'))} | {(r.get('score_total') or 0):.1f} "
            f"| {r['doc_delta']:+d} | {r['adj_score']:.1f} | {c}{call_emoji(c)} "
            f"| {fmt_lakh(r['alloc_inr'])} | {fno} | {link} |"
        )
    lines += [
        "",
        f"**Total deployed**: {fmt_lakh(total_alloc)} of {fmt_lakh(capital)}.",
        "",
        "## Sector mix",
        "",
    ]
    sector_alloc: dict[str, float] = {}
    for r in top_n:
        s = (r.get("sector") or "Other")
        sector_alloc[s] = sector_alloc.get(s, 0) + r["alloc_inr"]
    sec_sorted = sorted(sector_alloc.items(), key=lambda kv: kv[1], reverse=True)
    lines.append("| Sector | Allocation | % of basket |")
    lines.append("|---|---:|---:|")
    for s, a in sec_sorted:
        lines.append(f"| {s} | {fmt_lakh(a)} | {a/total_alloc*100:.1f}% |")
    lines += [
        "",
        "- This is research, **not** financial advice.",
        "- The cash investor's view is concentrated by definition (top 15 of 50). "
        "For diversification across factors, combine with the F&O hedging table "
        "in `nifty50_fno_top.md`.",
    ]
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[G] wrote {out_path}  ({len(top_n)} rows, total alloc Rs.{total_alloc/1e5:,.2f}L)")


def write_buy_basket_report(rows: list[dict], out_path: Path, capital: float,
                            universe_label: str) -> None:
    """All BUY-rated rows, 100% capital allocated across them.

    Output is a single combined report with both equity and (where available)
    F&O sizing, since the user wants 'all BUY' visibility for the full
    next-250 universe (mixed F&O and cash-only).
    """
    buy_rows = [r for r in rows if r.get("verdict") == "BUY"]
    buy_rows.sort(key=lambda r: (r["adj_score"], r.get("score_total") or 0),
                  reverse=True)
    if not buy_rows:
        out_path.write_text(
            f"# {universe_label} - BUY basket\n\n"
            f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_\n\n"
            "No stocks in the universe carried a BUY verdict from the deep-dive "
            "subagents. Nothing to allocate.\n",
            encoding="utf-8")
        print(f"[G] wrote {out_path}  (0 BUY rows)")
        return

    compute_allocations(buy_rows, capital)
    n_fno = sum(1 for r in buy_rows if r.get("fno_eligible"))
    capital_lakh = capital / 1e5

    lines = [
        f"# {universe_label} - BUY basket (100% capital across all BUY-rated stocks)",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_  ",
        f"_Universe: {len(rows)} stocks scanned, "
        f"**{len(buy_rows)} BUY-rated** by deep-dive subagents._  ",
        f"_F&O subset of the BUY list: {n_fno} of {len(buy_rows)}._  ",
        f"_Capital base: Rs.{capital_lakh:,.0f} Lakh (Rs.{capital/1e7:.2f} Cr) - "
        f"100% deployed across BUY names._",
        "",
        "## How this list was built",
        "",
        "1. **Step A**: built the universe from NSE indices (Next 50 + Midcap 150 + Smallcap 50).",
        "2. **Step A.5**: enriched every stock with F&O lot size and 1-lot "
        "contract value/margin (from NSE F&O master CSV). Non-F&O stocks marked accordingly.",
        "3. **Step B**: composite-scored every stock on 8 pillars (Growth, "
        "Quality, Valuation, Balance sheet, Institutional, Promoter, Momentum, "
        "F&O tradeability) - 100-pt scale.",
        "4. **Step C.5**: pre-fetched concalls + investor presentations + "
        "quarterly result PDFs into the local cache.",
        "5. **Step D**: parallel subagents wrote a 14-section deep-dive analysis "
        "for each stock (network-locked).",
        "6. **Step E**: applied doc-adjusted score - **BUY +5, HOLD 0, SELL -10** "
        "based on each subagent's FINAL TRANSACTION PROPOSAL.",
        "7. **Step G** (this file): filtered to verdict == BUY, allocated 100% of "
        "capital across the resulting basket using the score-weighted formula "
        "`weight = clip(3 + 9*norm, 3, 12)` then renormalised so total = 100%.",
        "",
        "## BUY basket - allocation table",
        "",
        "| # | Ticker | Name | Sector | Mcap (Cr) | Base | D | Adj | Alloc | "
        "Alloc % | F&O? | Lot | Margin/lot | # Lots | Margin used | Link |",
        "|---:|---|---|---|---:|---:|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---|",
    ]
    total_alloc = 0.0
    total_margin = 0.0
    for i, r in enumerate(buy_rows, 1):
        sector = (r.get("sector") or
                  r.get("screener_classification", {}).get("Sector") or "-")[:20]
        margin = r.get("est_margin_inr") or 0
        n_lots = int(r["alloc_inr"] // margin) if margin else 0
        lot_too_big = (margin > r["alloc_inr"]) if margin else False
        flag = " (1 lot > alloc!)" if lot_too_big else ""
        margin_used = n_lots * margin
        total_alloc += r["alloc_inr"]
        total_margin += margin_used
        link = f"[md]({r.get('deepdive_path', '')})" if r.get("deepdive_path") else "-"
        fno = "Y" if r.get("fno_eligible") else "N"
        lot = r.get("lot_size_current") if r.get("fno_eligible") else "-"
        margin_disp = fmt_lakh(margin) if r.get("fno_eligible") else "-"
        lots_disp = (f"{n_lots}{flag}" if r.get("fno_eligible") else "-")
        margin_used_disp = fmt_lakh(margin_used) if r.get("fno_eligible") else "-"
        lines.append(
            f"| {i} | `{r['ticker']}` | {r['name'][:25]} | {sector} "
            f"| {fmt_inr(r.get('mcap_cr'))} | {(r.get('score_total') or 0):.1f} "
            f"| {r['doc_delta']:+d} | {r['adj_score']:.1f} "
            f"| {fmt_lakh(r['alloc_inr'])} | {r['alloc_inr']/capital*100:.2f}% "
            f"| {fno} | {lot} | {margin_disp} | {lots_disp} "
            f"| {margin_used_disp} | {link} |"
        )

    lines += [
        "",
        f"**Summary:**  ",
        f"- Total allocation deployed: {fmt_lakh(total_alloc)} of "
        f"{fmt_lakh(capital)}  ({total_alloc/capital*100:.1f}%)  ",
        f"- BUY positions: **{len(buy_rows)}** "
        f"(F&O eligible: {n_fno}, cash-only: {len(buy_rows) - n_fno})  ",
        f"- Total estimated initial margin if all F&O legs are taken at 1 "
        f"lot per allocation: {fmt_lakh(total_margin)}  ",
        "",
        "## Sector mix",
        "",
        "| Sector | # Stocks | Allocation | % of basket |",
        "|---|---:|---:|---:|",
    ]
    sector_alloc: dict[str, list] = {}
    for r in buy_rows:
        s = (r.get("sector") or
             r.get("screener_classification", {}).get("Sector") or "Other")
        sector_alloc.setdefault(s, [0, 0.0])
        sector_alloc[s][0] += 1
        sector_alloc[s][1] += r["alloc_inr"]
    sec_sorted = sorted(sector_alloc.items(), key=lambda kv: kv[1][1], reverse=True)
    for s, (n, a) in sec_sorted:
        lines.append(f"| {s} | {n} | {fmt_lakh(a)} | {a/total_alloc*100:.1f}% |")

    lines += [
        "",
        "## Reading the columns",
        "",
        "- **Base**: composite score (0-100) from 8-pillar quick scoring (Step B)",
        "- **D**: doc-evidence delta (+5 BUY, 0 HOLD, -10 SELL) from the subagent's final call",
        "- **Adj**: Base + D - the score this list is sorted by",
        "- **Alloc / Alloc %**: rupee + percent allocation from the basket "
        "(formula: `3 + 9*norm`, clipped [3,12], renormalised so basket sums to 100%)",
        "- **F&O?**: Y if the stock is in the NSE F&O master, N otherwise",
        "- **Lot / Margin/lot**: NSE lot size and ~20% rule-of-thumb initial "
        "margin (SPAN+Exposure) for current expiry; '-' for cash-only names",
        "- **# Lots**: floor(Alloc / Margin/lot) - how many lots the basket "
        "allocation supports if you choose the futures route",
        "- **Margin used**: # Lots * Margin/lot - actual margin tied up if the "
        "F&O leg is executed at the suggested lot count",
        "",
        "## Notes",
        "",
        "- This is research, **not** financial advice.",
        "- Per-stock thesis, risks, entry/stop guidance, and the explicit "
        "BUY/HOLD/SELL reasoning are in the per-stock MD files linked in the "
        "rightmost column.",
        "- The BUY threshold here is the subagent's verdict, not the raw 8-pillar "
        "score. A stock with Base=72 (would score BUY by the 65 cutoff) but "
        "verdict=HOLD after reading concalls is **excluded** from this basket.",
        "- For non-F&O names, only the equity/cash allocation applies. The "
        "Lot / Margin columns are intentionally blank.",
    ]
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[G] wrote {out_path}  "
          f"({len(buy_rows)} BUY rows, total alloc Rs.{total_alloc/1e5:,.2f}L)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ranked", required=True)
    ap.add_argument("--verdicts", required=True)
    ap.add_argument("--analyses-dir", required=True)
    ap.add_argument("--fno-out", help="Top-N F&O report path (default mode)")
    ap.add_argument("--cash-out", help="Top-N cash report path (default mode)")
    ap.add_argument("--buy-only", action="store_true",
                    help="Filter to verdict==BUY only and write a single "
                         "basket report with 100%% capital allocated across "
                         "all BUY names (overrides --fno-out/--cash-out)")
    ap.add_argument("--buy-out",
                    help="Output path for --buy-only mode "
                         "(default: <ranked-stem>_buy_basket.md)")
    ap.add_argument("--universe-label", default="Universe",
                    help="Display name for the universe (e.g. 'Next 250')")
    ap.add_argument("--capital", type=float, default=10_000_000.0,
                    help="Total capital in INR (default Rs.1 Cr)")
    ap.add_argument("--top", type=int, default=15)
    args = ap.parse_args()

    if not args.buy_only and not (args.fno_out and args.cash_out):
        ap.error("either --buy-only OR both --fno-out and --cash-out are required")

    ranked = json.loads(Path(args.ranked).read_text(encoding="utf-8"))
    verdicts = json.loads(Path(args.verdicts).read_text(encoding="utf-8"))
    print(f"[E] joining {len(ranked)} ranked rows with {len(verdicts)} verdicts")

    merged = merge(ranked, verdicts)

    # Persist intermediate
    ranked_path = Path(args.ranked)
    inter_path = ranked_path.with_name(
        ranked_path.stem.replace("_ranked", "") + "_ranked_doc_adjusted.json"
    )
    inter_path.write_text(json.dumps(merged, indent=2), encoding="utf-8")
    print(f"[E] wrote {inter_path}")

    if args.buy_only:
        buy_out = Path(args.buy_out) if args.buy_out else \
            ranked_path.with_name(ranked_path.stem.replace("_ranked", "") +
                                  "_buy_basket.md")
        write_buy_basket_report(merged, buy_out, args.capital,
                                args.universe_label)
    else:
        write_fno_report(merged, Path(args.fno_out), args.capital, args.top,
                         args.analyses_dir)
        write_cash_report(merged, Path(args.cash_out), args.capital, args.top)
    return 0


if __name__ == "__main__":
    sys.exit(main())
