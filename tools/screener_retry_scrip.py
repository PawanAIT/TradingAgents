"""Retry only the SCRIP-XXXXXX failures via name-based search."""
import json, time, urllib.parse, re
from pathlib import Path
import requests

REPO = Path(r"C:\Users\kumarpawa\TradingAgents")
PAGES_DIR = REPO / "data" / "screener_pages"

H = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}
S = requests.Session(); S.headers.update(H)

# (ticker, query name) - try cleaned-up names
TARGETS = [
    ("SCRIP-216021", "ITCONS E Solutions"),
    ("SCRIP-130259", "Inter State Oil Carrier"),
    ("SCRIP-121232", "Sunil Industries"),
    ("SCRIP-132373", "WEP Solutions"),
    ("SCRIP-316080", "Subam Papers"),
    ("SCRIP-126841", "Shakti Press"),
    ("SCRIP-121234", "Sri Nachammai Cotton Mills"),
    ("SCRIP-267528", "Vistar Amar"),
    ("SCRIP-320351", "True Colors"),
    ("SCRIP-127005", "Shree Pacetronix"),
    ("SCRIP-307712", "Logica Infoway"),
    ("SCRIP-112115", "Rose Merc"),
    ("SCRIP-131716", "Tricom Fruit Products"),
    ("SCRIP-319436", "Mahamaya Lifesciences"),
]


def get(url, retries=4, base=4.0):
    for i in range(retries):
        try:
            r = S.get(url, timeout=20)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 503):
                time.sleep(base * (2 ** i))
                continue
            return r
        except Exception:
            time.sleep(base * (2 ** i))
    return None


def search(q):
    r = get(f"https://www.screener.in/api/company/search/?q={urllib.parse.quote(q)}")
    if not r or r.status_code != 200: return None
    try:
        results = r.json()
    except Exception:
        return None
    if not results: return None
    # First match
    return results[0]["url"]


def main():
    ok = 0; still = []
    for i, (t, q) in enumerate(TARGETS, 1):
        out = PAGES_DIR / f"{t}.html"
        if out.exists() and out.stat().st_size > 5000:
            ok += 1
            continue
        url = search(q)
        if not url:
            print(f"[{i:02d}/{len(TARGETS)}] {t:<14} {q:<32}  SEARCH-FAIL")
            still.append((t, q))
            time.sleep(3.0)
            continue
        r = get(f"https://www.screener.in{url}")
        if r and r.status_code == 200 and len(r.text) > 5000:
            out.write_text(r.text, encoding="utf-8")
            print(f"[{i:02d}/{len(TARGETS)}] {t:<14} {q:<32}  OK -> {url}")
            ok += 1
        else:
            print(f"[{i:02d}/{len(TARGETS)}] {t:<14} {q:<32}  DOWNLOAD-FAIL ({r.status_code if r else 'no resp'})")
            still.append((t, q))
        time.sleep(3.0)
    print(f"\nOK: {ok}    Still failing: {len(still)}")
    for t, q in still:
        print(f"  - {t}  ({q})")


if __name__ == "__main__":
    main()
