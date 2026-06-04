"""
Phase 1+2: Resolve every fresh-entry ticker on screener.in, download the page,
parse rich fundamentals, and produce a ranked screening JSON.

Output:
  data/screener_pages/<TICKER>.html   -- raw HTML cache
  data/screener_ranked.json           -- sorted by composite score, with allocation
"""
from __future__ import annotations

import json, math, re, sys, time, urllib.parse
from pathlib import Path

import requests
from bs4 import BeautifulSoup

REPO_ROOT = Path(r"C:\Users\kumarpawa\TradingAgents")
DATA_DIR = REPO_ROOT / "data"
PAGES_DIR = DATA_DIR / "screener_pages"
PAGES_DIR.mkdir(parents=True, exist_ok=True)
JSON_IN = Path(r"C:\Users\KUMARP~1\AppData\Local\Temp\investors\fresh_entries.json")

# Resolved URLs for SCRIP-XXXXXX tickers (BSE-numeric) - established via search API
SCRIP_URL_MAP = {
    "SCRIP-130259": "/company/530259/",
    "SCRIP-121232": "/company/521232/",
    "SCRIP-132373": "/company/532373/",
    "SCRIP-316080": "/company/544267/consolidated/",
    "SCRIP-126841": "/company/526841/",
    "SCRIP-121234": "/company/521234/",
    "SCRIP-267528": "/company/538565/",
    "SCRIP-320351": "/company/544531/",
    "SCRIP-127005": "/company/527005/consolidated/",
    "SCRIP-307712": "/company/543746/",
    "SCRIP-112115": "/company/512115/consolidated/",
    "SCRIP-131716": "/company/531716/",
    "SCRIP-319436": "/company/544611/consolidated/",
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
session = requests.Session()
session.headers.update(HEADERS)

INVESTOR_WEIGHT = {
    'Ashish Kacholia': 6, 'Mukul Agrawal': 6, 'Vijay Kedia': 6,
    'Madhusudan Kela': 6, 'Abakkus Fund (Sunil Singhania)': 6,
    'Ashish Dhawan': 5, 'Akash Bhanshali': 5, 'Dolly Khanna': 5,
    'Anil Kumar Goel': 4, 'Porinju V Veliyath': 4, 'Vikas Khemani': 4,
    'Ramesh Damani': 4, 'Nemish S Shah': 4,
    'Ashok Kumar Jain': 3, 'Shivani Tejas Trivedi': 3, 'Manish Jain': 3,
    'Sanjay Singal': 2, 'Sanjiv Dhireshbhai Shah': 2, 'Sharad Kanayalal Shah': 2,
    'Sanjay Kumar Agarwal': 2, 'Suresh Kumar Agarwal': 2, 'Vanaja Sundar Iyer': 2,
    'Mahendra Girdharilal': 1, 'Dheeraj Kumar Lohia': 1,
    'Dipak Kanayalal Shah': 1, 'Raj Kumar Lohia': 1,
}
INSTITUTIONAL = {
    'Life Insurance Corporation (LIC)': 4,
    'Government of Singapore (GIC)': 4,
    'Abu Dhabi Investment Authority (ADIA)': 4,
    'Vanguard Fund': 3, 'Goldman Sachs': 3, 'Nomura India': 3,
    '3P India Equity Fund': 4, 'Cohesion MK Best Ideas Sub-Trust': 4,
    'Massachusetts Institute of Technology': 3, 'Tata Sons': 3,
}


def search_screener(query: str):
    try:
        r = session.get(
            f"https://www.screener.in/api/company/search/?q={urllib.parse.quote(query)}",
            timeout=15)
        if r.status_code != 200:
            return None
        results = r.json()
        if results:
            return results[0]["url"]
    except Exception:
        return None
    return None


def resolve_screener_url(raw_ticker: str, company_name: str):
    if raw_ticker.upper().startswith("SCRIP-"):
        return search_screener(company_name)
    for suffix in ("consolidated/", ""):
        url = f"https://www.screener.in/company/{raw_ticker}/{suffix}"
        try:
            r = session.get(url, timeout=15)
            if r.status_code == 200:
                return f"/company/{raw_ticker}/{suffix}"
        except Exception:
            pass
    return search_screener(company_name)


def download_page(url_path: str, ticker: str):
    out = PAGES_DIR / f"{ticker}.html"
    if out.exists() and out.stat().st_size > 5000:
        return out.read_text(encoding="utf-8", errors="ignore")
    try:
        r = session.get(f"https://www.screener.in{url_path}", timeout=20)
        if r.status_code != 200:
            return None
        out.write_text(r.text, encoding="utf-8")
        return r.text
    except Exception:
        return None


def _to_num(s):
    if s is None: return None
    s = str(s).strip().replace(",", "").replace("\u20b9", "").replace("%", "")
    if s in ("", "-", "NaN"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def parse_top_ratios(soup):
    out = {}
    ul = soup.find("ul", id="top-ratios")
    if not ul: return out
    for li in ul.find_all("li", recursive=False):
        name_span = li.find("span", class_="name")
        val_span = li.find("span", class_="nowrap")
        if not name_span or not val_span: continue
        out[name_span.get_text(" ", strip=True)] = val_span.get_text(" ", strip=True)
    return out


def parse_pros_cons(soup):
    pros, cons = [], []
    pdiv = soup.find("div", class_="pros")
    cdiv = soup.find("div", class_="cons")
    if pdiv:
        pros = [li.get_text(" ", strip=True) for li in pdiv.find_all("li")]
    if cdiv:
        cons = [li.get_text(" ", strip=True) for li in cdiv.find_all("li")]
    return pros, cons


def parse_growth_tables(soup):
    out = {}
    for t in soup.find_all("table", class_="ranges-table"):
        th = t.find("th")
        if not th: continue
        title = th.get_text(" ", strip=True)
        rows = {}
        for tr in t.find_all("tr"):
            tds = tr.find_all("td")
            if len(tds) == 2:
                k = tds[0].get_text(" ", strip=True).rstrip(":")
                v = tds[1].get_text(" ", strip=True).rstrip("%").strip()
                try:
                    rows[k] = float(v) if v else None
                except ValueError:
                    rows[k] = None
        out[title] = rows
    return out


def parse_sector_industry(soup):
    out = {}
    for a in soup.find_all("a", title=True):
        title = a.get("title")
        if title in ("Broad Sector", "Sector", "Broad Industry", "Industry"):
            out[title] = a.get_text(" ", strip=True)
    return out


def parse_shareholding(soup):
    out = {}
    section = soup.find("section", id="shareholding")
    if not section: return out
    table = section.find("table")
    if not table: return out
    headers = [th.get_text(" ", strip=True) for th in table.find_all("th")]
    if not headers: return out
    out["latest_quarter"] = headers[-1]
    for tr in table.find_all("tr"):
        cells = tr.find_all("td")
        if not cells: continue
        label = cells[0].get_text(" ", strip=True).rstrip(" +")
        if not label or len(cells) < 2: continue
        last_val = cells[-1].get_text(" ", strip=True).rstrip("%").strip()
        try:
            out[label] = float(last_val) if last_val else None
        except ValueError:
            out[label] = None
    return out


def parse_quarter_results(soup):
    out = {}
    sec = soup.find("section", id="quarters")
    if not sec: return out
    table = sec.find("table")
    if not table: return out
    headers = [th.get_text(" ", strip=True) for th in table.find_all("th")]
    if len(headers) < 2: return out
    out["latest_quarter"] = headers[-1]
    KEYS = {"Sales", "Sales\u00a0+", "Operating Profit", "OPM %",
            "Net Profit", "Net Profit\u00a0+", "EPS in Rs"}
    for tr in table.find_all("tr"):
        cells = tr.find_all("td")
        if not cells: continue
        label = cells[0].get_text(" ", strip=True).rstrip(" +")
        # Strip trailing space-plus signs
        label_clean = label.replace("\u00a0", " ").strip()
        if label_clean in {k.replace("\u00a0", " ").strip() for k in KEYS} or \
           label_clean in ("Sales", "Net Profit", "Operating Profit", "OPM %", "EPS in Rs"):
            last_val = cells[-1].get_text(" ", strip=True).rstrip("%").replace(",", "").strip()
            try:
                out[label_clean] = float(last_val) if last_val else None
            except ValueError:
                out[label_clean] = None
    return out


def parse_company_name(soup):
    h1 = soup.find("h1")
    return h1.get_text(" ", strip=True) if h1 else None


def parse_page(html_text):
    soup = BeautifulSoup(html_text, "html.parser")
    pros, cons = parse_pros_cons(soup)
    return {
        "company_name":   parse_company_name(soup),
        "top_ratios":     parse_top_ratios(soup),
        "pros":           pros,
        "cons":           cons,
        "growth":         parse_growth_tables(soup),
        "classification": parse_sector_industry(soup),
        "shareholding":   parse_shareholding(soup),
        "quarter":        parse_quarter_results(soup),
    }


def score(parsed, investors):
    s = {}
    tr = parsed["top_ratios"]; g = parsed["growth"]; sh = parsed["shareholding"]

    def topnum(key):
        v = tr.get(key) or tr.get(key.replace(" ", "\u00a0"))
        if v is None: return None
        return _to_num(re.sub(r"[^\d.\-]", "", v))

    mcap_cr = topnum("Market Cap")
    pe = topnum("Stock P/E")
    bv = topnum("Book Value")
    cp = topnum("Current Price")
    pb = (cp / bv) if (cp and bv and bv > 0) else None
    div_yld = topnum("Dividend Yield")
    roce = topnum("ROCE")
    roe_top = topnum("ROE")

    sg = g.get("Compounded Sales Growth", {})
    pg = g.get("Compounded Profit Growth", {})
    sp = g.get("Stock Price CAGR", {})
    re_ = g.get("Return on Equity", {})

    quality = 0.0
    if roe_top is not None: quality += max(0, min(10, roe_top * 10/25))
    if re_.get("5 Years") is not None: quality += max(0, min(5, re_["5 Years"] * 5/25))
    if re_.get("3 Years") is not None: quality += max(0, min(3, re_["3 Years"] * 3/25))
    if roce is not None:    quality += max(0, min(7, roce * 7/30))
    if pg.get("5 Years") is not None: quality += max(0, min(5, pg["5 Years"] * 5/40))
    if sg.get("5 Years") is not None: quality += max(0, min(3, sg["5 Years"] * 3/30))
    quality += max(-2, min(2, len(parsed["pros"]) - len(parsed["cons"])))
    s["quality"] = round(min(35, quality), 2)

    val = 0.0
    if pe is not None:
        if pe < 0: val += 0
        elif pe < 8:  val += 12
        elif pe < 25: val += 12 - (pe - 8) / 17 * 4
        elif pe < 50: val += 8 - (pe - 25) / 25 * 6
        else:         val += max(0, 2 - (pe - 50) / 50 * 2)
    if pb is not None and pb > 0:
        if pb < 1.5:   val += 5
        elif pb < 5:   val += 5 - (pb - 1.5) / 3.5 * 4
        elif pb < 10:  val += 1
        else:          val += 0
    if div_yld is not None and div_yld > 0:
        val += min(3, div_yld)
    s["value"] = round(min(20, val), 2)

    mom = 0.0
    if sp.get("1 Year") is not None: mom += max(-2, min(8, (sp["1 Year"] + 20) / 70 * 8))
    if pg.get("TTM") is not None:    mom += max(-2, min(4, pg["TTM"] / 50 * 4))
    if sg.get("TTM") is not None:    mom += max(-2, min(3, sg["TTM"] / 30 * 3))
    s["momentum"] = round(min(15, max(-2, mom)), 2)

    size = 0.0
    if mcap_cr is not None:
        if mcap_cr < 50:       size += 4
        elif mcap_cr < 200:    size += 9
        elif mcap_cr < 2000:   size += 13
        elif mcap_cr < 10000:  size += 12
        elif mcap_cr < 50000:  size += 10
        else:                  size += 7
    promoter = sh.get("Promoters")
    if promoter is not None:
        if promoter >= 50:  size += 2
        elif promoter >= 35: size += 1
    s["size_liq"] = round(min(15, size), 2)

    sig = 0.0
    for inv in investors:
        w = INVESTOR_WEIGHT.get(inv["name"], INSTITUTIONAL.get(inv["name"], 1))
        sig += w * min(2.5, math.log10(max(inv["pct"], 0.5) + 1))
    s["superinv_signal"] = round(min(15, sig), 2)

    s["total"] = round(s["quality"] + s["value"] + s["momentum"] + s["size_liq"] + s["superinv_signal"], 2)

    s["mcap_cr"] = mcap_cr; s["pe"] = pe; s["pb"] = round(pb, 2) if pb else None
    s["roce"] = roce; s["roe_last_yr"] = roe_top
    s["roe_5y"] = re_.get("5 Years"); s["roe_3y"] = re_.get("3 Years")
    s["sales_5y"] = sg.get("5 Years"); s["sales_ttm"] = sg.get("TTM")
    s["profit_5y"] = pg.get("5 Years"); s["profit_ttm"] = pg.get("TTM")
    s["price_1y"] = sp.get("1 Year")
    s["promoter_pct"] = sh.get("Promoters"); s["fii_pct"] = sh.get("FIIs"); s["dii_pct"] = sh.get("DIIs")
    s["div_yield"] = div_yld; s["current_price"] = cp
    return s


def main():
    data = json.loads(JSON_IN.read_text())
    by_ticker = {}
    for inv in data:
        for e in inv["fresh_entries"]:
            t = e["ticker"]
            by_ticker.setdefault(t, {"company": e["company"], "investors": []})
            by_ticker[t]["investors"].append({
                "name": inv["name"], "pct": e["pct"], "value_cr": e["value_cr"],
            })

    print(f"Unique tickers: {len(by_ticker)}\n")
    parsed_all = []
    failed = []
    for i, (raw, meta) in enumerate(by_ticker.items(), 1):
        # 1) Use cached page if we already have it - avoid re-hitting screener
        cached = PAGES_DIR / f"{raw}.html"
        if raw.upper().startswith("SCRIP-") and raw in SCRIP_URL_MAP:
            url = SCRIP_URL_MAP[raw]
        else:
            url = f"/company/{raw}/consolidated/"
        if cached.exists() and cached.stat().st_size > 5000:
            html_text = cached.read_text(encoding="utf-8", errors="ignore")
        else:
            url = resolve_screener_url(raw, meta["company"])
            if not url:
                print(f"[{i:02d}/{len(by_ticker)}] {raw:<14} {meta['company'][:38]:<38}  RESOLVE-FAIL")
                failed.append({"ticker": raw, "company": meta["company"], "reason": "could not resolve"})
                time.sleep(0.4)
                continue
            html_text = download_page(url, raw)
            if not html_text:
                print(f"[{i:02d}/{len(by_ticker)}] {raw:<14} {meta['company'][:38]:<38}  DOWNLOAD-FAIL")
                failed.append({"ticker": raw, "company": meta["company"], "reason": "download failed"})
                time.sleep(0.4)
                continue
        parsed = parse_page(html_text)
        try:
            sc = score(parsed, meta["investors"])
        except Exception as ex:
            print(f"[{i:02d}/{len(by_ticker)}] {raw:<14} {meta['company'][:38]:<38}  SCORE-FAIL: {ex}")
            failed.append({"ticker": raw, "company": meta["company"], "reason": f"score: {ex}"})
            time.sleep(0.4)
            continue

        rec = {
            "ticker": raw, "company": meta["company"], "investors": meta["investors"],
            "screener_url": f"https://www.screener.in{url}" if url.startswith("/") else url,
            "sector": parsed["classification"].get("Sector"),
            "industry": parsed["classification"].get("Industry"),
            "pros": parsed["pros"], "cons": parsed["cons"],
            "growth": parsed["growth"], "shareholding": parsed["shareholding"],
            "quarter": parsed["quarter"], "score": sc,
        }
        parsed_all.append(rec)
        print(f"[{i:02d}/{len(by_ticker)}] {raw:<14} {meta['company'][:38]:<38}  total={sc['total']:>5}  q={sc['quality']:>5} v={sc['value']:>5} m={sc['momentum']:>5} sz={sc['size_liq']:>5} sig={sc['superinv_signal']:>5}")
        if not cached.exists() or cached.stat().st_size < 5000:
            time.sleep(0.35)

    parsed_all.sort(key=lambda r: r["score"]["total"], reverse=True)

    top15 = parsed_all[:15]
    if top15:
        scores = [r["score"]["total"] for r in top15]
        smin, smax = min(scores), max(scores)
        norm = [(s - smin) / (smax - smin) if smax > smin else 0.5 for s in scores]
        weights = [3 + n * 9 for n in norm]
        wsum = sum(weights)
        weights = [w * 100 / wsum for w in weights]
        weights = [max(3.0, min(12.0, w)) for w in weights]
        wsum = sum(weights)
        weights = [w * 100 / wsum for w in weights]
        for r, w in zip(top15, weights):
            r["allocation_pct"] = round(w, 2)
            r["allocation_inr_lakh"] = round(w, 2)

    out = {
        "generated_at": "2026-05-07",
        "total_screened": len(parsed_all),
        "failed": failed,
        "ranked": parsed_all,
    }
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "screener_ranked.json").write_text(
        json.dumps(out, indent=2, default=str), encoding="utf-8")
    print(f"\nSaved: {DATA_DIR / 'screener_ranked.json'}")
    print(f"Scored: {len(parsed_all)}    Failed: {len(failed)}")
    print("\nTOP 20:")
    print(f"{'Rank':<5}{'Ticker':<14}{'Company':<42}{'Total':>7}{'Qual':>6}{'Val':>6}{'Mom':>6}{'Size':>6}{'Sig':>6}")
    for i, r in enumerate(parsed_all[:20], 1):
        sc = r["score"]
        print(f"{i:<5}{r['ticker']:<14}{r['company'][:40]:<42}{sc['total']:>7}{sc['quality']:>6}{sc['value']:>6}{sc['momentum']:>6}{sc['size_liq']:>6}{sc['superinv_signal']:>6}")


if __name__ == "__main__":
    main()
