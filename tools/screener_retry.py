"""Retry just the failed tickers with longer delays."""
import json, time, urllib.parse, sys
from pathlib import Path
import requests

REPO = Path(r"C:\Users\kumarpawa\TradingAgents")
PAGES_DIR = REPO / "data" / "screener_pages"
RANKED = REPO / "data" / "screener_ranked.json"
JSON_IN = Path(r"C:\Users\KUMARP~1\AppData\Local\Temp\investors\fresh_entries.json")

H = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
S = requests.Session(); S.headers.update(H)


def get(url, retries=4, base_delay=3.0):
    for i in range(retries):
        try:
            r = S.get(url, timeout=20)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 503):
                time.sleep(base_delay * (2 ** i))
                continue
            return r
        except Exception as ex:
            time.sleep(base_delay * (2 ** i))
    return None


def search(q):
    r = get(f"https://www.screener.in/api/company/search/?q={urllib.parse.quote(q)}")
    if not r or r.status_code != 200:
        return None
    try:
        results = r.json()
    except Exception:
        return None
    return results[0]["url"] if results else None


def resolve(ticker, name):
    if ticker.upper().startswith("SCRIP-"):
        return search(name)
    for suffix in ("consolidated/", ""):
        u = f"https://www.screener.in/company/{ticker}/{suffix}"
        r = get(u)
        if r and r.status_code == 200:
            return f"/company/{ticker}/{suffix}"
    return search(name)


def download(path, ticker):
    out = PAGES_DIR / f"{ticker}.html"
    if out.exists() and out.stat().st_size > 5000:
        return True
    r = get(f"https://www.screener.in{path}")
    if r and r.status_code == 200 and len(r.text) > 5000:
        out.write_text(r.text, encoding="utf-8")
        return True
    return False


def main():
    fresh = json.loads(JSON_IN.read_text())
    by_ticker = {}
    for inv in fresh:
        for e in inv["fresh_entries"]:
            t = e["ticker"]
            by_ticker.setdefault(t, {"company": e["company"]})

    # find which already succeeded (have a downloaded HTML > 5KB)
    todo = []
    for t, m in by_ticker.items():
        f = PAGES_DIR / f"{t}.html"
        if f.exists() and f.stat().st_size > 5000:
            continue
        todo.append((t, m["company"]))

    print(f"Retrying {len(todo)} failed tickers with longer delays...\n")
    ok = 0; still_fail = []
    for i, (t, name) in enumerate(todo, 1):
        url = resolve(t, name)
        if not url:
            print(f"[{i:02d}/{len(todo)}] {t:<14} {name[:38]:<38}  RESOLVE-FAIL")
            still_fail.append({"ticker": t, "company": name, "reason": "resolve"})
            time.sleep(2.0)
            continue
        if download(url, t):
            print(f"[{i:02d}/{len(todo)}] {t:<14} {name[:38]:<38}  OK -> {url}")
            ok += 1
        else:
            print(f"[{i:02d}/{len(todo)}] {t:<14} {name[:38]:<38}  DOWNLOAD-FAIL")
            still_fail.append({"ticker": t, "company": name, "reason": "download"})
        time.sleep(2.0)

    print(f"\nRecovered: {ok}    Still failing: {len(still_fail)}")
    for f in still_fail:
        print(f"  - {f['ticker']:<14} {f['company']}    ({f['reason']})")


if __name__ == "__main__":
    main()
