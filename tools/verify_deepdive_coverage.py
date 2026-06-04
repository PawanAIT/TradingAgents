"""
Step D.4 - verify deep-dive coverage and extract verdicts.

Confirms:
  1. All N expected MDs exist
  2. Each has sections 1 through 14
  3. Each ends with `FINAL TRANSACTION PROPOSAL: **BUY/HOLD/SELL**`
  4. The verdict matches one of {BUY, HOLD, SELL}

Output:
  - data/<universe>_verdicts.json  (rank, ticker, verdict, length_bytes)
  - prints summary table

Usage:
    python -m tools.verify_deepdive_coverage \\
        --in data/nifty50_ranked.json \\
        --analyses-dir analyses_topmcap \\
        --out data/nifty50_verdicts.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VERDICT_RE = re.compile(
    r"FINAL\s+TRANSACTION\s+PROPOSAL:\s*\*\*(BUY|HOLD|SELL)\*\*",
    re.IGNORECASE,
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", required=True)
    ap.add_argument("--analyses-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rank-offset", type=int, default=0,
                    help="Add this offset to internal rank when locating "
                         "the file (e.g. 50 if next250 was written at "
                         "ranks 51..300)")
    args = ap.parse_args()

    universe = json.loads(Path(args.in_path).read_text(encoding="utf-8"))
    universe.sort(key=lambda r: r.get("score_total", 0), reverse=True)
    analyses_dir = Path(args.analyses_dir)

    verdicts = []
    missing = []
    bad_verdict = []
    missing_sections = []

    expected_sections = [
        "## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6.", "## 7.",
        "## 8.", "## 9.", "## 10.", "## 11.", "## 12.", "## 13.", "## 14.",
    ]

    for rank, row in enumerate(universe, 1):
        ticker = row["ticker"]
        file_rank = rank + args.rank_offset
        # Check the canonical filename pattern; allow 2-digit, 3-digit, or unpadded
        candidates = [
            analyses_dir / f"{file_rank:03d}_{ticker}.md",
            analyses_dir / f"{file_rank:02d}_{ticker}.md",
            analyses_dir / f"{file_rank}_{ticker}.md",
        ]
        md = next((c for c in candidates if c.exists()), None)
        if not md:
            missing.append((rank, ticker))
            continue

        text = md.read_text(encoding="utf-8", errors="ignore")
        size = len(text)

        # Section coverage check
        missing_secs = [s for s in expected_sections if s not in text]
        if missing_secs:
            missing_sections.append((rank, ticker, missing_secs))

        # Verdict extraction
        m = VERDICT_RE.search(text)
        if not m:
            bad_verdict.append((rank, ticker))
            verdict = "?"
        else:
            verdict = m.group(1).upper()

        verdicts.append({
            "rank": rank,
            "ticker": ticker,
            "name": row["name"],
            "score_total": row.get("score_total"),
            "mcap_cr": row.get("mcap_cr"),
            "sector": row.get("sector"),
            "fno_eligible": row.get("fno_eligible"),
            "verdict": verdict,
            "file": str(md),
            "size_bytes": size,
        })

    Path(args.out).write_text(json.dumps(verdicts, indent=2), encoding="utf-8")

    counts = {"BUY": 0, "HOLD": 0, "SELL": 0, "?": 0}
    for v in verdicts:
        counts[v["verdict"]] = counts.get(v["verdict"], 0) + 1

    print(f"[D.4] coverage check on {analyses_dir}/")
    print(f"  Found {len(verdicts)}/{len(universe)} MDs")
    print(f"  Verdicts: BUY={counts['BUY']}  HOLD={counts['HOLD']}  "
          f"SELL={counts['SELL']}  ?={counts.get('?',0)}")
    if missing:
        print(f"\n  [FAIL] {len(missing)} MDs missing:")
        for r, t in missing:
            print(f"    rank {r:>2} {t}")
    if missing_sections:
        print(f"\n  [WARN] {len(missing_sections)} MDs missing sections:")
        for r, t, secs in missing_sections:
            print(f"    rank {r:>2} {t}: missing {secs}")
    if bad_verdict:
        print(f"\n  [WARN] {len(bad_verdict)} MDs missing FINAL TRANSACTION PROPOSAL:")
        for r, t in bad_verdict:
            print(f"    rank {r:>2} {t}")

    if missing or bad_verdict:
        print(f"\n[D.4] FAIL")
        return 1
    print(f"\n[D.4] PASS - all {len(verdicts)} stocks fully covered")
    print(f"     wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
