"""Phase: deep document analysis.

For each of the top-15 ranked stocks:
  1. Read the cached screener.in HTML page from data/screener_pages/<TICKER>.html
  2. Extract document links from the #documents section:
       - latest concall transcript (Raw Transcript PDF)
       - latest investor presentation (PPT PDF)
       - up to 3 most recent quarterly result PDFs (from announcements)
  3. Download to data/docs/<TICKER>/<filename>.pdf with rate-limit polite headers
  4. Extract text with pypdf -> data/docs/<TICKER>/<filename>.txt
  5. Build a structured per-stock summary -> data/docs/<TICKER>/SUMMARY.md
       - Management opening remarks (first chunk of transcript)
       - Numbers extracted via regex: order book, capex, revenue/profit guidance,
         margin guidance, debt, FY26/FY27 keywords
       - Q&A highlights (lines starting with "Q." or analyst name patterns)

The agent then reads each SUMMARY.md and rewrites the analysis MD files.
"""

from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
PAGES_DIR = ROOT / "data" / "screener_pages"
DOCS_DIR = ROOT / "data" / "docs"
RANKED = ROOT / "data" / "screener_ranked.json"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": UA,
    "Accept": "application/pdf,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.bseindia.com/",
}


def safe_name(url: str, hint: str = "") -> str:
    p = urlparse(url)
    base = Path(p.path).name or "doc"
    if hint:
        h = re.sub(r"[^A-Za-z0-9._-]+", "_", hint)[:60]
        base = f"{h}_{base}"
    return base[:120]


def download(url: str, target: Path, sleep: float = 1.0) -> bool:
    if target.exists() and target.stat().st_size > 1000:
        return True
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        r = requests.get(url, headers=HEADERS, timeout=45, stream=True)
        if r.status_code != 200:
            print(f"    HTTP {r.status_code} {url}")
            return False
        with open(target, "wb") as f:
            for chunk in r.iter_content(chunk_size=32 * 1024):
                if chunk:
                    f.write(chunk)
        time.sleep(sleep)
        size = target.stat().st_size
        if size < 1000:
            target.unlink(missing_ok=True)
            print(f"    too small ({size} B) {url}")
            return False
        return True
    except Exception as e:
        print(f"    ERR {e} {url}")
        return False


def extract_text(pdf_path: Path) -> str | None:
    try:
        reader = PdfReader(str(pdf_path))
        parts = []
        for page in reader.pages:
            try:
                parts.append(page.extract_text() or "")
            except Exception:
                continue
        text = "\n".join(parts)
        text = re.sub(r"\r", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = re.sub(r"[ \t]{2,}", " ", text)
        return text.strip()
    except Exception as e:
        print(f"    PDF parse err: {e}")
        return None


# -------- HTML parsing --------

def parse_concalls(soup: BeautifulSoup, max_n: int = 2) -> list[dict]:
    """Return up to max_n most recent (date, transcript_url, ppt_url) entries."""
    out = []
    section = soup.find("section", id="documents")
    if not section:
        return out
    concalls_div = section.find("div", class_=lambda c: c and "concalls" in c.split())
    if not concalls_div:
        return out
    for li in concalls_div.find_all("li"):
        date_div = li.find("div", class_=lambda c: c and "ink-600" in c.split())
        date = date_div.get_text(strip=True) if date_div else "?"
        transcript = None
        ppt = None
        for a in li.find_all("a", class_=lambda c: c and "concall-link" in c.split()):
            txt = a.get_text(strip=True).lower()
            href = a.get("href", "")
            if not href:
                continue
            if "transcript" in txt:
                transcript = href
            elif "ppt" in txt:
                ppt = href
        if transcript or ppt:
            out.append({"date": date, "transcript": transcript, "ppt": ppt})
        if len(out) >= max_n:
            break
    return out


def parse_quarterly_results(soup: BeautifulSoup, max_n: int = 2) -> list[dict]:
    """Return PDFs from the announcements section that look like quarterly results."""
    out = []
    section = soup.find("section", id="documents")
    if not section:
        return out
    ann_block = section.find("div", id="company-announcements-tab")
    if not ann_block:
        return out
    for li in ann_block.find_all("li"):
        a = li.find("a", href=True)
        if not a:
            continue
        title = a.get_text(" ", strip=True)
        href = a["href"]
        tl = title.lower()
        if any(k in tl for k in ("financial result", "outcome of board meeting",
                                  "audited financial", "unaudited financial",
                                  "quarterly result", "earnings", "press release",
                                  "investor presentation")):
            out.append({"title": title[:160], "url": href})
        if len(out) >= max_n:
            break
    return out


# -------- Summary builder --------

KEY_PATTERNS = [
    ("ORDER BOOK", r"order\s*book[^.\n]{0,200}"),
    ("PIPELINE",   r"(pipeline|tender(?:s|ed)?)[^.\n]{0,200}"),
    ("CAPEX",      r"(cap[\-\s]*ex|capital\s+expenditure)[^.\n]{0,200}"),
    ("GUIDANCE",   r"(guidance|target|aspire|expect|outlook)[^.\n]{0,200}"),
    ("MARGIN",     r"(EBITDA|operating margin|gross margin|PAT margin)[^.\n]{0,200}"),
    ("DEBT",       r"(debt|borrowing|leverage|net\s*debt)[^.\n]{0,200}"),
    ("FY26",       r"FY[\s\-]*2?6[^.\n]{0,200}"),
    ("FY27",       r"FY[\s\-]*2?7[^.\n]{0,200}"),
    ("RISK",       r"(risk|challenge|headwind|delay)[^.\n]{0,200}"),
    ("GROWTH",     r"(growth|revenue growth|topline)[^.\n]{0,200}"),
]


def build_summary(text: str, max_per_key: int = 4) -> dict:
    out = {"opening": "", "keywords": {}}
    # Opening: first 2500 chars stripped of front-matter (table-of-contents-y stuff)
    head = text[:6000]
    # Find a likely opening like "Good morning" / "Welcome" / "Ladies and gentlemen"
    m = re.search(
        r"(Good\s+(?:morning|afternoon|evening)|Welcome|Ladies and gentlemen|Thank you)",
        head, flags=re.I,
    )
    if m:
        out["opening"] = head[m.start():m.start() + 2500]
    else:
        out["opening"] = head[:2500]

    # Keyword scans
    for label, pat in KEY_PATTERNS:
        hits = []
        seen = set()
        for m in re.finditer(pat, text, flags=re.I):
            snippet = text[max(0, m.start() - 80):m.end() + 60]
            snippet = re.sub(r"\s+", " ", snippet).strip()
            key = snippet[:80].lower()
            if key in seen:
                continue
            seen.add(key)
            hits.append(snippet)
            if len(hits) >= max_per_key:
                break
        out["keywords"][label] = hits

    # Q&A: lines that look like analyst questions
    qa_hits = []
    for m in re.finditer(
        r"((?:Question|Q\.|Q\s*:|Analyst[^:\n]*:|[A-Z][a-z]+ [A-Z][a-z]+:)[^\n]{30,400})",
        text,
    ):
        s = re.sub(r"\s+", " ", m.group(1)).strip()
        qa_hits.append(s)
        if len(qa_hits) >= 12:
            break
    out["qa"] = qa_hits

    return out


def write_summary_md(ticker: str, company: str, sources: list[dict],
                     summaries: dict[str, dict], out_path: Path) -> None:
    md = [f"# Deep document summary — {company} (`{ticker}`)", ""]
    md.append("## Sources processed")
    md.append("")
    for s in sources:
        ok = "OK" if s.get("text") else "FAIL"
        md.append(f"- [{ok}] **{s['kind']}** ({s.get('date','?')}): `{s['filename']}`  "
                  f"({s.get('pages','?')} pages, {s.get('chars','?')} chars)")
        md.append(f"  - source URL: {s['url']}")
    md.append("")

    for fname, summ in summaries.items():
        md.append(f"## Extract — `{fname}`")
        md.append("")
        if summ.get("opening"):
            md.append("### Opening / management commentary")
            md.append("")
            md.append("```")
            md.append(summ["opening"][:2200])
            md.append("```")
            md.append("")
        kw = summ.get("keywords", {})
        if any(kw.values()):
            md.append("### Keyword hits")
            md.append("")
            for k, hits in kw.items():
                if not hits:
                    continue
                md.append(f"**{k}**")
                for h in hits:
                    md.append(f"- {h[:300]}")
                md.append("")
        if summ.get("qa"):
            md.append("### Q&A snippets")
            md.append("")
            for q in summ["qa"][:8]:
                md.append(f"- {q[:300]}")
            md.append("")

    out_path.write_text("\n".join(md), encoding="utf-8")


# -------- Main --------

def main() -> int:
    if not RANKED.exists():
        print(f"Missing {RANKED}")
        return 1
    ranked_doc = json.loads(RANKED.read_text(encoding="utf-8"))
    ranked = ranked_doc["ranked"] if isinstance(ranked_doc, dict) else ranked_doc
    top15 = ranked[:15]

    summary_index = []

    for rank, row in enumerate(top15, 1):
        ticker = row["ticker"]
        company = row["company"]
        page = PAGES_DIR / f"{ticker}.html"
        if not page.exists():
            print(f"[{rank:02d}] {ticker}: no cached HTML, skipping")
            continue
        soup = BeautifulSoup(page.read_text(encoding="utf-8", errors="ignore"),
                             "html.parser")
        concalls = parse_concalls(soup, max_n=2)
        qresults = parse_quarterly_results(soup, max_n=3)

        print(f"\n[{rank:02d}/15] {ticker:14s} concalls={len(concalls)} ann={len(qresults)}")

        sources: list[dict] = []
        out_dir = DOCS_DIR / ticker

        # Concall transcripts (max 1 latest)
        for c in concalls[:1]:
            if c.get("transcript"):
                fn = safe_name(c["transcript"], hint=f"transcript_{c['date'].replace(' ', '_')}")
                tgt = out_dir / fn
                ok = download(c["transcript"], tgt)
                sources.append({
                    "kind": "Concall transcript",
                    "date": c["date"],
                    "url": c["transcript"],
                    "filename": fn,
                    "downloaded": ok,
                })
            if c.get("ppt"):
                fn = safe_name(c["ppt"], hint=f"presentation_{c['date'].replace(' ', '_')}")
                tgt = out_dir / fn
                ok = download(c["ppt"], tgt)
                sources.append({
                    "kind": "Investor presentation",
                    "date": c["date"],
                    "url": c["ppt"],
                    "filename": fn,
                    "downloaded": ok,
                })

        # Quarterly result PDFs (max 1 most recent)
        for q in qresults[:1]:
            fn = safe_name(q["url"], hint="quarterly")
            tgt = out_dir / fn
            ok = download(q["url"], tgt)
            sources.append({
                "kind": q["title"][:60],
                "date": "recent",
                "url": q["url"],
                "filename": fn,
                "downloaded": ok,
            })

        # Extract + summarise each downloaded PDF
        summaries: dict[str, dict] = {}
        for s in sources:
            if not s["downloaded"]:
                s["text"] = False
                continue
            pdf_path = out_dir / s["filename"]
            txt_path = pdf_path.with_suffix(".txt")
            if not txt_path.exists() or txt_path.stat().st_size < 100:
                text = extract_text(pdf_path)
                if text is None:
                    s["text"] = False
                    continue
                txt_path.write_text(text, encoding="utf-8")
            else:
                text = txt_path.read_text(encoding="utf-8", errors="ignore")
            try:
                pages = len(PdfReader(str(pdf_path)).pages)
            except Exception:
                pages = "?"
            s.update({
                "text": True,
                "pages": pages,
                "chars": len(text),
            })
            summaries[s["filename"]] = build_summary(text)

        sum_path = out_dir / "SUMMARY.md"
        out_dir.mkdir(parents=True, exist_ok=True)
        write_summary_md(ticker, company, sources, summaries, sum_path)
        print(f"   -> {sum_path.relative_to(ROOT)}  ({sum(1 for s in sources if s.get('text'))}/{len(sources)} extracted)")
        summary_index.append({
            "rank": rank,
            "ticker": ticker,
            "company": company,
            "sources": sources,
            "summary_path": str(sum_path.relative_to(ROOT)),
        })

    (DOCS_DIR / "_index.json").write_text(json.dumps(summary_index, indent=2),
                                          encoding="utf-8")
    print(f"\nWrote index -> {(DOCS_DIR / '_index.json').relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
