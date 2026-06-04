"""
Step C.5 - pre-fetch concalls / investor presentations / quarterly result PDFs
for every stock in the universe so the parallel deep-dive subagents have only
local cache to read from (no network).

For each ticker in the universe JSON:
  - Read cached screener.in HTML at data/screener_pages/<TICKER>.html
  - Extract document links (concall transcripts, PPTs, quarterly result PDFs)
  - Download each to data/docs/<TICKER>/
  - Extract text via pypdf to data/docs/<TICKER>/<basename>.txt
  - Write a one-page docs index at data/docs/<TICKER>/INDEX.md

This is the **longest serial step** in the pipeline (1 req/s polite rate).
For Nifty50 expect roughly 5-10 minutes wall clock.

Usage:
    python -m tools.prefetch_universe_docs --in data/nifty50_ranked.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from bs4 import BeautifulSoup

# Reuse helpers from the existing fetch_documents.py
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.fetch_documents import (
    parse_concalls,
    parse_quarterly_results,
    download,
    extract_text,
    safe_name,
    DOCS_DIR,
)


def fetch_for_ticker(ticker: str, screener_html: Path, max_concalls: int = 1,
                     max_quarterly: int = 1) -> dict:
    """Returns a manifest dict describing what was downloaded for one ticker."""
    out_dir = DOCS_DIR / ticker
    out_dir.mkdir(parents=True, exist_ok=True)

    soup = BeautifulSoup(screener_html.read_text(encoding="utf-8", errors="ignore"),
                         "html.parser")
    concalls = parse_concalls(soup, max_n=max_concalls)
    qresults = parse_quarterly_results(soup, max_n=max_quarterly)

    sources: list[dict] = []

    for c in concalls:
        if c.get("transcript"):
            fn = safe_name(c["transcript"], hint=f"transcript_{c['date'].replace(' ', '_')}")
            tgt = out_dir / fn
            ok = download(c["transcript"], tgt)
            text_path = None
            if ok:
                text = extract_text(tgt)
                if text:
                    text_path = tgt.with_suffix(".txt")
                    text_path.write_text(text, encoding="utf-8")
            sources.append({
                "kind": "Concall transcript",
                "date": c["date"],
                "url": c["transcript"],
                "filename": fn,
                "downloaded": ok,
                "text_path": str(text_path) if text_path else None,
            })
        if c.get("ppt"):
            fn = safe_name(c["ppt"], hint=f"presentation_{c['date'].replace(' ', '_')}")
            tgt = out_dir / fn
            ok = download(c["ppt"], tgt)
            text_path = None
            if ok:
                text = extract_text(tgt)
                if text:
                    text_path = tgt.with_suffix(".txt")
                    text_path.write_text(text, encoding="utf-8")
            sources.append({
                "kind": "Investor presentation",
                "date": c["date"],
                "url": c["ppt"],
                "filename": fn,
                "downloaded": ok,
                "text_path": str(text_path) if text_path else None,
            })

    for q in qresults:
        fn = safe_name(q["url"], hint="quarterly")
        tgt = out_dir / fn
        ok = download(q["url"], tgt)
        text_path = None
        if ok:
            text = extract_text(tgt)
            if text:
                text_path = tgt.with_suffix(".txt")
                text_path.write_text(text, encoding="utf-8")
        sources.append({
            "kind": q["title"][:60],
            "date": "recent",
            "url": q["url"],
            "filename": fn,
            "downloaded": ok,
            "text_path": str(text_path) if text_path else None,
        })

    # Per-ticker INDEX.md
    idx_lines = [f"# {ticker} - documents fetched", ""]
    for s in sources:
        status = "OK" if s["downloaded"] else "FAILED"
        idx_lines.append(f"- [{status}] {s['kind']} ({s['date']})  ")
        idx_lines.append(f"  URL: {s['url']}")
        if s.get("text_path"):
            idx_lines.append(f"  Text: `{Path(s['text_path']).name}`")
        idx_lines.append("")
    (out_dir / "INDEX.md").write_text("\n".join(idx_lines), encoding="utf-8")

    return {
        "ticker": ticker,
        "n_sources": len(sources),
        "n_downloaded": sum(1 for s in sources if s["downloaded"]),
        "sources": sources,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", required=True)
    ap.add_argument("--manifest", default="data/nifty50_docs_manifest.json")
    ap.add_argument("--max-concalls", type=int, default=1)
    ap.add_argument("--max-quarterly", type=int, default=1)
    ap.add_argument("--start", type=int, default=0,
                    help="Resume from index N (zero-based) in the universe order")
    args = ap.parse_args()

    rows = json.loads(Path(args.in_path).read_text(encoding="utf-8"))
    print(f"[C.5] pre-fetching docs for {len(rows)} stocks (start={args.start})")

    manifest = []
    pages_dir = Path("data/screener_pages")
    t0 = time.time()
    for i, row in enumerate(rows):
        if i < args.start:
            continue
        ticker = row["ticker"]
        page = pages_dir / f"{ticker}.html"
        if not page.exists():
            print(f"  [{i+1:>3}/{len(rows)}] {ticker:14s} SKIP - no cached page")
            manifest.append({"ticker": ticker, "n_sources": 0, "n_downloaded": 0,
                             "skip_reason": "no_cached_page"})
            continue
        info = fetch_for_ticker(ticker, page,
                                max_concalls=args.max_concalls,
                                max_quarterly=args.max_quarterly)
        elapsed = time.time() - t0
        print(f"  [{i+1:>3}/{len(rows)}] {ticker:14s} "
              f"sources={info['n_sources']:>2} dl={info['n_downloaded']:>2}  "
              f"({elapsed:>6.1f}s elapsed)")
        manifest.append(info)
        # Persist manifest after every ticker so a crash doesn't lose progress
        Path(args.manifest).write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(f"\n[C.5] DONE in {time.time() - t0:.1f}s, wrote {args.manifest}")
    total_dl = sum(m.get("n_downloaded", 0) for m in manifest)
    total_src = sum(m.get("n_sources", 0) for m in manifest)
    print(f"     {total_dl}/{total_src} documents successfully downloaded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
