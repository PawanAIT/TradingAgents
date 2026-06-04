"""Update the FINAL TRANSACTION PROPOSAL line in 4 analysis files where the
doc-grounded synthesis downgraded the call from BUY to HOLD, and rebuild the
master superinvestor_top15.md to reflect the per-stock final call.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANAL_DIR = ROOT / "analyses"
MASTER = ROOT / "superinvestor_top15.md"
RANKED = ROOT / "data" / "screener_ranked.json"

# Final calls AFTER reading the docs
FINAL_CALLS: dict[str, str] = {
    "EIEL":         "BUY",
    "NMDC":         "HOLD",   # commodity bottom not confirmed; realisations falling
    "SEJALLTD":     "BUY",    # buy at floor only — promoter-debt yellow flag
    "CEMPRO":       "BUY",    # explicit guidance + low D/E + named investor
    "STAR":         "BUY",    # gross margin 60%+ confirmed structural
    "SCRIP-320351": "BUY",    # razor-and-blades unit economics confirmed
    "SHARDACROP":   "BUY",    # net cash + 1,070 product moat confirmed
    "APTUS":        "BUY",    # 22-24% AUM growth guided; AA stable
    "USHAMART":     "BUY",    # net cash + 19% margin + A+ rating
    "AKCAPIT":      "HOLD",   # no docs to validate
    "IIFL":         "BUY",    # 214% PAT recovery confirmed structural
    "CUMMINSIND":   "HOLD",   # Q3 sequential weakness + P/E 64
    "FINBUD":       "BUY",    # at floor only — thin margins
    "YAAP":         "HOLD",   # no docs to validate
    "COFORGE":      "BUY",    # $1.75B order book + 20.5% EBITDA guidance
}


def patch_final_call(md: str, ticker: str, call: str) -> str:
    """Update both the header (Final call: **BUY**) and the FINAL TRANSACTION PROPOSAL line."""
    md = re.sub(
        r"(Final call: \*\*)(BUY|HOLD|SELL)(\*\*)",
        rf"\g<1>{call}\g<3>",
        md,
        count=1,
    )
    md = re.sub(
        r"(FINAL TRANSACTION PROPOSAL: \*\*)(BUY|HOLD|SELL)(\*\*)",
        rf"\g<1>{call}\g<3>",
        md,
        count=1,
    )
    return md


def main() -> int:
    files = sorted(ANAL_DIR.glob("[0-9][0-9]_*.md"))
    print(f"Patching final calls in {len(files)} files...")
    for f in files:
        m = re.match(r"\d+_(.+)\.md$", f.name)
        if not m:
            continue
        ticker = m.group(1)
        call = FINAL_CALLS.get(ticker, "BUY")
        md = f.read_text(encoding="utf-8")
        md = patch_final_call(md, ticker, call)
        f.write_text(md, encoding="utf-8")
        print(f"  [{ticker:14s}] -> {call}")

    # Now rebuild the master report's table to include the final call column
    if MASTER.exists():
        master = MASTER.read_text(encoding="utf-8")
        # Find the table header line and add a "Call" column if not already present
        if "| Call |" not in master:
            # Add to header
            master = re.sub(
                r"(\| # \| Company \| Ticker \| Score \| Sector \| Super-investor\(s\) \| Mcap \| P/E \| ROE 5y \| Profit 5y CAGR \| Allocation \| Read \|)",
                r"\1 Call |",
                master,
                count=1,
            )
            master = re.sub(
                r"(\|---:\|---\|---\|---:\|---\|---\|---:\|---:\|---:\|---:\|---:\|---\|)",
                r"\1---|",
                master,
                count=1,
            )
            # Append the call to each table row
            ranked_doc = json.loads(RANKED.read_text(encoding="utf-8"))
            ranked = ranked_doc["ranked"] if isinstance(ranked_doc, dict) else ranked_doc
            tickers_in_order = [r["ticker"] for r in ranked[:15]]
            for ticker in tickers_in_order:
                call = FINAL_CALLS.get(ticker, "BUY")
                # Patch the row that ends with the analyses link for this ticker
                pattern = rf"(\| \[Read\]\(analyses/\d+_{re.escape(ticker)}\.md\) \|)$"
                master = re.sub(
                    pattern,
                    rf"\1 **{call}** |",
                    master,
                    count=1,
                    flags=re.M,
                )
        MASTER.write_text(master, encoding="utf-8")
        print(f"\nUpdated master: {MASTER.name}")

    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
