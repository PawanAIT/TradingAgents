"""
Step C.5 verifier - confirm every required local file exists before
dispatching parallel deep-dive subagents.

Usage:
    python -m tools.verify_cache_warm \\
        --batches-dir data/nifty50_batches
"""
from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batches-dir", required=True)
    args = ap.parse_args()

    batch_files = sorted(glob.glob(str(Path(args.batches_dir) / "batch_*.json")))
    if not batch_files:
        sys.exit(f"No batch_*.json files found in {args.batches_dir}")

    n_total = 0
    n_html_ok = 0
    n_docs_present = 0  # at least one PDF/text in docs dir
    missing_html: list[str] = []
    missing_docs: list[str] = []

    for bf in batch_files:
        b = json.loads(Path(bf).read_text(encoding="utf-8"))
        for s in b["stocks"]:
            n_total += 1
            html = Path(s["screener_html"])
            if html.exists() and html.stat().st_size > 1000:
                n_html_ok += 1
            else:
                missing_html.append(s["ticker"])
            docs_dir = Path(s["docs_dir"])
            if docs_dir.exists():
                pdfs = list(docs_dir.glob("*.pdf"))
                txts = list(docs_dir.glob("*.txt"))
                if pdfs or txts:
                    n_docs_present += 1
                else:
                    missing_docs.append(s["ticker"])
            else:
                missing_docs.append(s["ticker"])

    print(f"[verify] checked {n_total} stocks across {len(batch_files)} batches")
    print(f"  screener HTML present: {n_html_ok}/{n_total}")
    print(f"  docs dir non-empty:    {n_docs_present}/{n_total}")
    if missing_html:
        print(f"  [WARN] missing HTML for: {missing_html}")
    if missing_docs:
        print(f"  [INFO] no docs for: {missing_docs}")

    if missing_html:
        print("\n[verify] FAIL: screener HTML missing - re-run Step A.")
        return 1
    print("\n[verify] PASS - safe to dispatch parallel deep-dive subagents.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
