"""
Step C - generate the two interim ranking markdown reports.

  1. nifty50_full_ranking.md     - all 50 rows, sorted desc by composite score
  2. nifty50_fno_summary.md      - F&O-eligible subset (here: all 50), sorted desc

Both files exist BEFORE the deep-dive fan-out so the user has something to look
at while the parallel batch job runs.

Usage:
    python -m tools.write_interim_reports \\
        --in data/nifty50_ranked.json \\
        --full nifty50_full_ranking.md \\
        --fno  nifty50_fno_summary.md
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from datetime import datetime


def fmt_inr_cr(v):
    if v is None:
        return "-"
    return f"{v:,.0f}"


def fmt_inr_lakh(v):
    if v is None:
        return "-"
    return f"{v / 1e5:,.2f}L"


def top_drivers(comp: dict, k: int = 3) -> str:
    """Return a string like 'growth/quality/fno' for the k highest-scoring components."""
    items = []
    for name, det in comp.items():
        if isinstance(det, dict) and "pts" in det and "max" in det:
            pct = det["pts"] / det["max"] if det["max"] else 0
            items.append((name, det["pts"], pct))
    items.sort(key=lambda x: x[2], reverse=True)
    return "/".join(n for n, _, _ in items[:k])


def write_full_ranking(rows: list[dict], out_path: Path) -> None:
    lines = [
        "# Nifty50 - Full ranking (composite score)",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_  ",
        f"_Universe: {len(rows)} stocks (Nifty50 constituents from NSE)._  ",
        f"_Source: screener.in cached pages + NSE F&O lot master._",
        "",
        "Score breakdown (max): Growth 22 / Quality 18 / Valuation 13 / Balance 10 / "
        "Inst 9 / Promoter 9 / Momentum 9 / **F&O 10** = **100**",
        "",
        "| # | Ticker | Name | Sector | Mcap (Cr) | Score | F&O | Lot | Contract | Margin~ | Top 3 drivers |",
        "|---:|---|---|---|---:|---:|:---:|---:|---:|---:|---|",
    ]
    for i, r in enumerate(rows, 1):
        comp = r.get("score_components", {})
        sector = (r.get("sector") or r.get("screener_classification", {}).get("Sector") or "-")[:25]
        fno = "Y" if r.get("fno_eligible") else "N"
        lot = r.get("lot_size_current") or "-"
        cv = fmt_inr_lakh(r.get("contract_value_inr"))
        mg = fmt_inr_lakh(r.get("est_margin_inr"))
        drivers = top_drivers(comp)
        lines.append(
            f"| {i} | `{r['ticker']}` | {r['name'][:32]} | {sector} "
            f"| {fmt_inr_cr(r.get('mcap_cr'))} | {r.get('score_total', 0):.1f} "
            f"| {fno} | {lot} | Rs.{cv} | Rs.{mg} | {drivers} |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("**Notes**")
    lines.append("- All Nifty50 stocks are F&O eligible by NSE inclusion criteria.")
    lines.append("- Margin ~= 20% of contract value (rule-of-thumb across SPAN+Exposure).")
    lines.append("- This is an interim audit file produced before the deep-dive fan-out.")
    lines.append("- The companion file `nifty50_fno_summary.md` is the futures trader's quick-look.")
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[C] wrote {out_path}  ({len(rows)} rows)")


def write_fno_summary(rows: list[dict], out_path: Path) -> None:
    fno_rows = [r for r in rows if r.get("fno_eligible")]
    fno_rows.sort(key=lambda r: r.get("score_total", 0), reverse=True)

    lines = [
        "# Nifty50 - F&O quick-look (sorted by composite score)",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_  ",
        f"_F&O-eligible Nifty50 names: {len(fno_rows)} of {len(rows)}_  ",
        f"_Current expiry: {fno_rows[0].get('fno_expiry_current') if fno_rows else '-'}_  ",
        "",
        "**This is the futures trader's quick-look table.** It carries the lot size,",
        "estimated 1-lot contract value at last screener close, and an estimated",
        "exchange margin (~20% of contract value, SPAN+Exposure rule-of-thumb).",
        "",
        "Live basis / OI / IV columns are placeholders for the deep-dive enrichment",
        "step (NSE quote-derivative API requires a session bootstrap).",
        "",
        "| # | Ticker | Name | Sector | Score | Lot | Last close | Contract | Margin~ | Basis | OI 4w D | IV ATM |",
        "|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for i, r in enumerate(fno_rows, 1):
        sector = (r.get("sector") or r.get("screener_classification", {}).get("Sector") or "-")[:22]
        lc = r.get("last_close_screener")
        lc_str = f"Rs.{lc:,.0f}" if lc else "-"
        cv = fmt_inr_lakh(r.get("contract_value_inr"))
        mg = fmt_inr_lakh(r.get("est_margin_inr"))
        lines.append(
            f"| {i} | `{r['ticker']}` | {r['name'][:30]} | {sector} "
            f"| {r.get('score_total', 0):.1f} | {r.get('lot_size_current') or '-'} "
            f"| {lc_str} | Rs.{cv} | Rs.{mg} | _tbd_ | _tbd_ | _tbd_ |"
        )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("**Reading this table**")
    lines.append("- **Lot** = number of shares per futures contract.")
    lines.append("- **Contract** = lot size x last close = notional exposure of one lot.")
    lines.append("- **Margin~** = ~20% of contract value (initial margin estimate).")
    lines.append("- **Basis** = (futures - spot) / spot. Positive in normal contango,")
    lines.append("  negative in backwardation. _To be filled by Step E._")
    lines.append("- **OI 4w D** = % change in open interest over last 4 weeks (proxy for")
    lines.append("  positioning shift). _To be filled by Step E._")
    lines.append("- **IV ATM** = at-the-money implied volatility (annualised %).")
    lines.append("  _To be filled by Step E._")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[C] wrote {out_path}  ({len(fno_rows)} F&O rows)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", required=True)
    ap.add_argument("--full", required=True, help="Full ranking MD output")
    ap.add_argument("--fno", required=True, help="F&O quick-look MD output")
    args = ap.parse_args()

    rows = json.loads(Path(args.in_path).read_text(encoding="utf-8"))
    rows.sort(key=lambda r: r.get("score_total", 0), reverse=True)

    write_full_ranking(rows, Path(args.full))
    write_fno_summary(rows, Path(args.fno))
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
