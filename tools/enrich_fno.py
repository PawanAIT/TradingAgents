"""
Step A.5 — F&O enrichment for the top-N-by-mcap pipeline.

For each stock in the universe JSON:
  - Mark fno_eligible = True/False (membership in NSE F&O master list)
  - Capture lot_size for the current and next-month expiry
  - Estimate contract value at last close = lot_size * last_close
  - Estimate exchange margin (~18% of contract value as a rule-of-thumb)

Network: pulls one CSV from nsearchives.nseindia.com (~46 KB).
Cached at data/fo_mktlots.csv. Re-run with --refresh to redownload.

Output: enriches the universe JSON in-place (preserves all existing fields).

Usage:
    python -m tools.enrich_fno --universe data/nifty50_universe.json
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
from pathlib import Path

import requests

NSE_LOTS_URL = "https://nsearchives.nseindia.com/content/fo/fo_mktlots.csv"
LOTS_CACHE = Path("data/fo_mktlots.csv")

# Margin rule-of-thumb across most NSE stocks today (SPAN + Exposure ~18-22%)
DEFAULT_MARGIN_PCT = 0.20

# Tickers where the screener.in symbol differs from NSE F&O symbol.
# Add more entries here if Nifty50 -> F&O lookup misses.
SYMBOL_MAP = {
    # screener -> nse f&o
    # (Currently empty for Nifty50 — all 50 names match exactly.)
}


def fetch_lots_csv(refresh: bool = False) -> Path:
    """Download the NSE F&O lot-size master CSV (cached on disk)."""
    if LOTS_CACHE.exists() and not refresh:
        return LOTS_CACHE
    LOTS_CACHE.parent.mkdir(parents=True, exist_ok=True)
    print(f"[A.5] downloading {NSE_LOTS_URL}")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                     "AppleWebKit/537.36 Chrome/124.0.0.0",
        "Accept": "text/csv,*/*;q=0.8",
    }
    r = requests.get(NSE_LOTS_URL, headers=headers, timeout=30)
    r.raise_for_status()
    LOTS_CACHE.write_bytes(r.content)
    print(f"[A.5] cached {len(r.content)} bytes -> {LOTS_CACHE}")
    return LOTS_CACHE


def parse_lots_csv(path: Path) -> tuple[dict[str, dict[str, int]], list[str]]:
    """
    Parse the NSE lots CSV and return:
        - lots: { SYMBOL: { 'EXPIRY_TAG': lot_size_int, ... } }
        - expiry_columns: list of expiry tags in order, e.g. ['MAY-26','JUN-26',...]
    """
    raw = path.read_text(encoding="utf-8", errors="ignore")
    reader = csv.reader(raw.splitlines())
    rows = [[c.strip() for c in row] for row in reader if row]
    if not rows:
        raise RuntimeError("Empty fo_mktlots.csv")
    header = rows[0]
    # Header: UNDERLYING, SYMBOL, MAY-26, JUN-26, ...
    expiry_cols = [h for h in header[2:] if re.match(r"^[A-Z]{3}-\d{2}$", h)]
    expiry_idx = {h: i for i, h in enumerate(header)}

    lots: dict[str, dict[str, int]] = {}
    for row in rows[1:]:
        if len(row) < 3:
            continue
        symbol = row[expiry_idx["SYMBOL"]] if "SYMBOL" in expiry_idx else row[1]
        if not symbol or symbol == "SYMBOL":
            continue
        per_expiry = {}
        for tag in expiry_cols:
            v = row[expiry_idx[tag]] if tag in expiry_idx else ""
            v = v.strip()
            if v and v != "-":
                try:
                    per_expiry[tag] = int(v)
                except ValueError:
                    pass
        if per_expiry:
            lots[symbol] = per_expiry
    return lots, expiry_cols


def get_last_close_from_screener(html_path: str | None) -> float | None:
    """Cheap parse of Current Price from a cached screener page."""
    if not html_path:
        return None
    p = Path(html_path)
    if not p.exists():
        return None
    try:
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        ul = soup.find("ul", id="top-ratios")
        if not ul:
            return None
        for li in ul.find_all("li", recursive=False):
            name = li.find("span", class_="name")
            if name and "current price" in name.get_text(" ", strip=True).lower():
                num = li.find("span", class_="number")
                if num:
                    txt = num.get_text(strip=True).replace(",", "")
                    if txt:
                        return float(txt)
    except Exception:
        return None
    return None


def enrich(universe_path: Path, refresh: bool) -> int:
    universe = json.loads(universe_path.read_text(encoding="utf-8"))
    if not isinstance(universe, list):
        sys.exit("universe JSON must be a list")

    csv_path = fetch_lots_csv(refresh=refresh)
    lots_by_symbol, expiry_cols = parse_lots_csv(csv_path)
    fno_master = set(lots_by_symbol.keys())
    print(f"[A.5] parsed {len(fno_master)} F&O symbols, {len(expiry_cols)} expiries")

    if expiry_cols:
        # The first expiry column is normally current month, second is next.
        cur_tag, next_tag = expiry_cols[0], (expiry_cols[1] if len(expiry_cols) > 1 else None)
    else:
        cur_tag, next_tag = None, None

    matched = 0
    unmatched: list[str] = []
    for row in universe:
        ticker = row.get("ticker", "")
        # Apply symbol map if needed (screener -> NSE F&O).
        nse_symbol = SYMBOL_MAP.get(ticker, ticker)
        per_expiry = lots_by_symbol.get(nse_symbol)
        is_fno = per_expiry is not None
        row["fno_eligible"] = is_fno
        row["fno_symbol"] = nse_symbol if is_fno else None
        if is_fno:
            matched += 1
            row["lot_size_current"] = per_expiry.get(cur_tag) if cur_tag else None
            row["lot_size_next"] = per_expiry.get(next_tag) if next_tag else None
            row["fno_expiry_current"] = cur_tag
            row["fno_expiry_next"] = next_tag
            # Contract value + estimated margin
            last_close = get_last_close_from_screener(row.get("cached_page_path"))
            row["last_close_screener"] = last_close
            if last_close and row.get("lot_size_current"):
                cv = row["lot_size_current"] * last_close
                row["contract_value_inr"] = round(cv, 2)
                row["est_margin_inr"] = round(cv * DEFAULT_MARGIN_PCT, 2)
                row["est_margin_pct"] = DEFAULT_MARGIN_PCT
            else:
                row["contract_value_inr"] = None
                row["est_margin_inr"] = None
                row["est_margin_pct"] = None
        else:
            unmatched.append(ticker)
            row["lot_size_current"] = None
            row["lot_size_next"] = None
            row["fno_expiry_current"] = None
            row["fno_expiry_next"] = None
            row["contract_value_inr"] = None
            row["est_margin_inr"] = None
            row["est_margin_pct"] = None

    universe_path.write_text(json.dumps(universe, indent=2), encoding="utf-8")
    print(f"\n[A.5] DONE: {matched}/{len(universe)} stocks matched to F&O master")
    print(f"     current expiry: {cur_tag} | next expiry: {next_tag}")
    if unmatched:
        print(f"     [WARN] {len(unmatched)} unmatched: {unmatched}")
    print(f"     wrote {universe_path}")

    print(f"\n     Top 5 F&O contracts by contract value:")
    enriched = [r for r in universe if r.get("contract_value_inr")]
    enriched.sort(key=lambda r: r["contract_value_inr"] or 0, reverse=True)
    for r in enriched[:5]:
        cv = r["contract_value_inr"] / 1e5  # in lakh
        mg = (r["est_margin_inr"] or 0) / 1e5
        print(f"       {r['ticker']:12s} lot={r['lot_size_current']:>6} "
              f"contract=Rs.{cv:>7,.2f}L margin~Rs.{mg:>6,.2f}L")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--universe", required=True, help="Path to universe JSON to enrich in place")
    ap.add_argument("--refresh", action="store_true", help="Force re-download of fo_mktlots.csv")
    args = ap.parse_args()
    return enrich(Path(args.universe), args.refresh)


if __name__ == "__main__":
    sys.exit(main())
