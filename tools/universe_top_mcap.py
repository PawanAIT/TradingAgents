"""
Step A of the top-mcap basket pipeline (AGENTS.md).

Build a universe of N tickers + their screener URLs and cached pages.

Modes:
  --source nifty50    -> read NSE Nifty50 CSV (data/ind_nifty50list.csv)
                        Useful for the test run.
  --source nifty250   -> NOT YET (would need NSE Nifty500 CSV + filter top 250
                        by mcap from screener)
  --source screener   -> screener.in custom screen by mcap desc, page through.

Output:
  data/<NAME>_universe.json   -- array of {ticker, name, sector, mcap_cr,
                                            screener_url, cached_page_path}
  data/screener_pages/<TICKER>.html   -- raw page (shared cache)
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

# Reuse session/headers/helpers from screener_screen.py
sys.path.insert(0, str(Path(__file__).resolve().parent))
from screener_screen import (  # noqa: E402
    session, HEADERS, _to_num, parse_top_ratios, parse_company_name,
    parse_sector_industry,
)
from bs4 import BeautifulSoup  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
DATA_DIR = REPO / "data"
PAGES_DIR = DATA_DIR / "screener_pages"
PAGES_DIR.mkdir(parents=True, exist_ok=True)


def fetch_with_retry(url: str, retries: int = 3, base: float = 2.0):
    for i in range(retries):
        try:
            r = session.get(url, timeout=20)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 503):
                time.sleep(base * (2 ** i))
                continue
            return r
        except Exception:
            time.sleep(base * (2 ** i))
    return None


def resolve_screener_url(symbol: str, name: str) -> str | None:
    """Try /company/<SYMBOL>/consolidated/, then /company/<SYMBOL>/, then
    fall back to the search API."""
    for suffix in ("consolidated/", ""):
        path = f"/company/{symbol}/{suffix}"
        r = fetch_with_retry(f"https://www.screener.in{path}")
        if r and r.status_code == 200 and len(r.text) > 5000:
            return path
    # Search-API fallback
    try:
        q = urllib.parse.quote(name)
        r = session.get(
            f"https://www.screener.in/api/company/search/?q={q}",
            timeout=15,
        )
        if r.status_code == 200:
            results = r.json()
            if results:
                return results[0]["url"]
    except Exception:
        pass
    return None


def cache_page(url_path: str, ticker: str) -> Path | None:
    out = PAGES_DIR / f"{ticker}.html"
    if out.exists() and out.stat().st_size > 5000:
        return out
    r = fetch_with_retry(f"https://www.screener.in{url_path}")
    if not r or r.status_code != 200:
        return None
    out.write_text(r.text, encoding="utf-8")
    return out


def parse_mcap_from_page(html_text: str) -> float | None:
    """Extract market cap (in Cr) from cached screener page."""
    soup = BeautifulSoup(html_text, "html.parser")
    ratios = parse_top_ratios(soup)
    raw = ratios.get("Market Cap") or ratios.get("Market Capitalization")
    if not raw:
        return None
    # Strip "₹ ", "Cr.", commas
    cleaned = re.sub(r"[^\d.\-]", "", raw)
    return _to_num(cleaned)


def parse_sector_from_page(html_text: str) -> str | None:
    soup = BeautifulSoup(html_text, "html.parser")
    cls = parse_sector_industry(soup)
    return cls.get("Sector") or cls.get("Broad Sector")


def build_next200(rate_sec: float, refresh: bool) -> list[dict]:
    """Next-200 universe: positions 301-500 by mcap.

    Source = NSE Nifty 500 CSV minus the 300 stocks already resolved by
    build_nifty50() + build_next250().  Yields ~200 fresh tickers ranked
    by screener mcap.
    """
    n500 = DATA_DIR / "ind_nifty500list.csv"
    if not n500.exists():
        sys.exit(
            f"ERROR: {n500} missing. Download from\n"
            "https://archives.nseindia.com/content/indices/ind_nifty500list.csv"
        )
    # Tickers already covered by the prior top-300
    seen: set[str] = set()
    for prior in (DATA_DIR / "nifty50_universe.json",
                  DATA_DIR / "next250_universe.json"):
        if prior.exists():
            for r in json.loads(prior.read_text(encoding="utf-8")):
                seen.add(r["ticker"])
    rows = _load_csvs([n500])
    fresh = [r for r in rows if r["ticker"] not in seen]
    print(f"[A] Nifty500 CSV: {len(rows)} rows; {len(seen)} already covered; "
          f"{len(fresh)} fresh to resolve (target ranks 301-500)")
    return _resolve_and_cache(fresh, rate_sec, refresh)


def build_nifty50(rate_sec: float, refresh: bool) -> list[dict]:
    csv_path = DATA_DIR / "ind_nifty50list.csv"
    if not csv_path.exists():
        sys.exit(
            f"ERROR: {csv_path} missing. Download from\n"
            "https://archives.nseindia.com/content/indices/ind_nifty50list.csv"
        )
    rows = _load_csvs([csv_path])
    print(f"[A] loaded {len(rows)} Nifty50 constituents from CSV")
    return _resolve_and_cache(rows, rate_sec, refresh)


def build_next250(rate_sec: float, refresh: bool) -> list[dict]:
    """Next-250 universe: positions 51-300 by mcap.

    NSE indices: Nifty Next 50 (51-100) + Nifty Midcap 150 (101-250)
                 + Nifty Smallcap 50 (251-300) = 250 stocks.
    """
    csvs = [DATA_DIR / "ind_next50.csv",
            DATA_DIR / "ind_midcap150.csv",
            DATA_DIR / "ind_smallcap50.csv"]
    missing = [str(c) for c in csvs if not c.exists()]
    if missing:
        sys.exit(f"ERROR: missing CSVs: {missing}\n"
                 "Download from https://nsearchives.nseindia.com/content/indices/")
    rows = _load_csvs(csvs)
    # De-duplicate by ticker symbol (in case any name appears in two indices)
    seen, deduped = set(), []
    for r in rows:
        if r["ticker"] in seen:
            continue
        seen.add(r["ticker"])
        deduped.append(r)
    print(f"[A] loaded {len(deduped)} stocks from Next50+Midcap150+Smallcap50 "
          f"(de-duplicated from {len(rows)})")
    return _resolve_and_cache(deduped, rate_sec, refresh)


def _load_csvs(csv_paths: list[Path]) -> list[dict]:
    rows: list[dict] = []
    for p in csv_paths:
        with p.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rows.append({
                    "ticker": r["Symbol"].strip(),
                    "name": r["Company Name"].strip(),
                    "industry": r.get("Industry", "").strip(),
                    "isin": r.get("ISIN Code", "").strip(),
                })
    return rows


def _resolve_and_cache(rows: list[dict], rate_sec: float, refresh: bool) -> list[dict]:
    out = []
    for i, row in enumerate(rows, 1):
        sym = row["ticker"]
        cached = PAGES_DIR / f"{sym}.html"
        if cached.exists() and cached.stat().st_size > 5000 and not refresh:
            url_path = f"/company/{sym}/consolidated/"
            html = cached.read_text(encoding="utf-8", errors="ignore")
            print(f"  [{i:>3}/{len(rows)}] {sym:14s} CACHED")
        else:
            url_path = resolve_screener_url(sym, row["name"])
            if not url_path:
                print(f"  [{i:>3}/{len(rows)}] {sym:14s} *** UNRESOLVED ***")
                continue
            cached = cache_page(url_path, sym)
            if not cached:
                print(f"  [{i:>3}/{len(rows)}] {sym:14s} *** PAGE FETCH FAILED ***")
                continue
            html = cached.read_text(encoding="utf-8", errors="ignore")
            print(f"  [{i:>3}/{len(rows)}] {sym:14s} fetched -> {url_path}")
            time.sleep(rate_sec)

        mcap = parse_mcap_from_page(html)
        sector = parse_sector_from_page(html) or row["industry"]
        out.append({
            "ticker": sym,
            "name": row["name"],
            "industry": row["industry"],
            "sector": sector,
            "isin": row["isin"],
            "mcap_cr": mcap,
            "screener_url": f"https://www.screener.in{url_path}",
            "cached_page_path": str(cached.relative_to(REPO)).replace("\\", "/"),
        })
    out.sort(key=lambda x: (x["mcap_cr"] or 0), reverse=True)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=["nifty50", "next250", "next200"], default="nifty50",
                    help="Universe source: nifty50 / next250 (51-300) / next200 (301-500).")
    ap.add_argument("--out", required=True, help="Output JSON path.")
    ap.add_argument("--rate", type=float, default=1.0,
                    help="Seconds between screener requests (default 1.0).")
    ap.add_argument("--refresh", action="store_true",
                    help="Re-download even cached pages.")
    args = ap.parse_args()

    if args.source == "nifty50":
        universe = build_nifty50(args.rate, args.refresh)
    elif args.source == "next250":
        universe = build_next250(args.rate, args.refresh)
    elif args.source == "next200":
        universe = build_next200(args.rate, args.refresh)
    else:
        sys.exit(f"Unknown source: {args.source}")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(universe, indent=2), encoding="utf-8")

    n_with_mcap = sum(1 for u in universe if u["mcap_cr"])
    print(f"\n[A] DONE: {len(universe)} stocks, {n_with_mcap} with mcap parsed")
    print(f"     wrote {out_path}")
    if universe:
        print(f"\n     Top 5 by mcap:")
        for u in universe[:5]:
            mc = u["mcap_cr"] or 0
            print(f"       {u['ticker']:12s} {u['name'][:35]:35s} Rs.{mc:>10,.0f} Cr")
        missing = [u["ticker"] for u in universe if not u["mcap_cr"]]
        if missing:
            print(f"\n     [WARN] {len(missing)} stock(s) without mcap: {missing}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
