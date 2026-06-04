"""Phase 3a: Auto-inject the deep-dive document evidence section into each top-15 analysis MD file.

Reads:
  - data/docs/_index.json (which sources were processed per stock)
  - data/docs/<TICKER>/SUMMARY.md (the keyword/Q&A scrapes)
  - data/docs/<TICKER>/<filename>.txt (the raw extracted text, for selecting top quotes)
  - analyses/NN_TICKER.md (the existing analysis)

Writes back to analyses/NN_TICKER.md with a new section:
  "## 11. Deep dive — latest concall & investor presentation"
inserted between sections 10 (announcements) and 12 (Portfolio Manager's call).

If the analysis already has section 11 from a prior run, it is REPLACED.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANAL_DIR = ROOT / "analyses"
DOCS_DIR = ROOT / "data" / "docs"
RANKED = ROOT / "data" / "screener_ranked.json"
INDEX = DOCS_DIR / "_index.json"


def cleanup_snippet(s: str, maxlen: int = 280) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("INR", "₹").replace("Rs.", "₹").replace("Rs ", "₹")
    if len(s) > maxlen:
        s = s[: maxlen - 1].rsplit(" ", 1)[0] + "…"
    return s


def parse_summary(path: Path) -> dict:
    if not path.exists():
        return {}
    txt = path.read_text(encoding="utf-8", errors="ignore")
    out = {"keywords": {}, "qa": [], "openings": []}
    cur_doc = None
    cur_section = None
    cur_kw = None
    for line in txt.splitlines():
        if line.startswith("## Extract — `"):
            cur_doc = line.split("`")[1] if "`" in line else None
            cur_section = None
            cur_kw = None
            continue
        if line.startswith("### Opening"):
            cur_section = "opening"
            buf = []
            continue
        if line.startswith("### Keyword hits"):
            cur_section = "kw"
            continue
        if line.startswith("### Q&A"):
            cur_section = "qa"
            continue
        if cur_section == "opening":
            if line.startswith("```"):
                if "buf" in dir() and buf:
                    out["openings"].append({"doc": cur_doc, "text": "\n".join(buf)})
                    buf = []
                continue
            buf.append(line)
        elif cur_section == "kw":
            m = re.match(r"\*\*([A-Z _]+)\*\*", line)
            if m:
                cur_kw = m.group(1).strip()
                out["keywords"].setdefault(cur_kw, [])
                continue
            if line.startswith("- ") and cur_kw:
                out["keywords"][cur_kw].append(line[2:].strip())
        elif cur_section == "qa":
            if line.startswith("- "):
                out["qa"].append(line[2:].strip())
    return out


def pick_quotes_from_text(txt_path: Path, max_n: int = 5) -> list[str]:
    """Pick clean management quotes from the raw transcript text.
    Looks for lines like 'Name: <quote>' where the quote is 80-300 chars and
    contains forward-looking words.
    """
    if not txt_path.exists():
        return []
    text = txt_path.read_text(encoding="utf-8", errors="ignore")
    out: list[str] = []
    seen: set[str] = set()
    pat = re.compile(
        r"([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+){0,3}):\s*([^\n]{120,400})"
    )
    keep_kw = re.compile(
        r"\b(target|expect|guidance|order book|capex|margin|FY2[5-9]|grow|invest|"
        r"plan|opportunit|debt|profitab|EBITDA|revenue|outlook|tender|pipeline)",
        re.I,
    )
    for m in pat.finditer(text):
        speaker = m.group(1).strip()
        quote = re.sub(r"\s+", " ", m.group(2)).strip()
        if not keep_kw.search(quote):
            continue
        if speaker.lower() in {"moderator", "operator"}:
            continue
        sig = quote[:80].lower()
        if sig in seen:
            continue
        seen.add(sig)
        out.append(f"**{speaker}:** {cleanup_snippet(quote, 380)}")
        if len(out) >= max_n:
            break
    return out


def pick_analyst_questions(txt_path: Path, max_n: int = 5) -> list[str]:
    """Pick analyst Q&A turns — these are the bear-case probes."""
    if not txt_path.exists():
        return []
    text = txt_path.read_text(encoding="utf-8", errors="ignore")
    out: list[str] = []
    seen: set[str] = set()
    # Pattern: "<Name>: <question text containing '?'>"
    pat = re.compile(
        r"([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+){0,3}):\s*([^\n]*\?[^\n]{0,300})"
    )
    bear_kw = re.compile(
        r"\b(why|risk|concern|delay|working capital|debt|stretched|margin compression|"
        r"slowdown|competition|losing|guidance cut|miss|down|fall|pressure)",
        re.I,
    )
    for m in pat.finditer(text):
        speaker = m.group(1).strip()
        q = re.sub(r"\s+", " ", m.group(2)).strip()
        if speaker.lower() in {"moderator", "operator"}:
            continue
        # Prefer questions with bear keywords; otherwise still include if it's a
        # substantive, multi-clause question.
        score = 1 if bear_kw.search(q) else 0
        if len(q) < 60:
            continue
        sig = q[:80].lower()
        if sig in seen:
            continue
        seen.add(sig)
        out.append((score, f"**{speaker}:** {cleanup_snippet(q, 380)}"))
    out.sort(key=lambda x: -x[0])
    return [s for _, s in out[:max_n]]


def best_keyword_hits(parsed: dict, label: str, max_n: int = 4) -> list[str]:
    hits = parsed.get("keywords", {}).get(label, [])
    out, seen = [], set()
    for h in hits:
        h = cleanup_snippet(h, 320)
        sig = h[:60].lower()
        if sig in seen:
            continue
        seen.add(sig)
        out.append(h)
        if len(out) >= max_n:
            break
    return out


def build_section(rank: int, ticker: str, company: str, sources: list[dict],
                  parsed: dict, raw_txt_paths: list[Path]) -> str:
    lines: list[str] = []
    lines.append("## 11. Deep dive — latest concall & investor presentation")
    lines.append("")

    # Sources processed
    if sources:
        lines.append("**Documents read:**")
        for s in sources:
            ok = "✅" if s.get("text") else "❌"
            kind = s.get("kind", "Doc")
            date = s.get("date", "?")
            url = s.get("url", "")
            pages = s.get("pages", "?")
            lines.append(f"- {ok} {kind} ({date}) — {pages} pages — [PDF]({url})")
        lines.append("")
    else:
        lines.append("_No concall transcript or investor presentation could be downloaded for this stock from screener.in._")
        lines.append("")
        return "\n".join(lines) + "\n"

    # Operational evidence (order book / pipeline / capex / guidance / margin / debt)
    sections_to_render = [
        ("ORDER BOOK", "📊 Order book"),
        ("PIPELINE", "🛠️ Pipeline / tenders"),
        ("CAPEX", "💸 Capex plans"),
        ("GUIDANCE", "🎯 Guidance / outlook"),
        ("MARGIN", "📈 Margin commentary"),
        ("DEBT", "💳 Debt / leverage"),
        ("FY26", "📅 FY26 / FY27 commentary"),
        ("FY27", None),  # merge under FY26 header
    ]
    rendered_any = False
    fy_combined: list[str] = []
    for label, header in sections_to_render:
        hits = best_keyword_hits(parsed, label, max_n=4)
        if not hits:
            continue
        if label in ("FY26", "FY27"):
            fy_combined.extend(hits)
            continue
        rendered_any = True
        lines.append(f"### {header}")
        lines.append("")
        for h in hits:
            lines.append(f"- {h}")
        lines.append("")
    if fy_combined:
        rendered_any = True
        # dedupe
        seen, dedup = set(), []
        for h in fy_combined:
            sig = h[:60].lower()
            if sig in seen:
                continue
            seen.add(sig)
            dedup.append(h)
        lines.append("### 📅 FY26 / FY27 commentary")
        lines.append("")
        for h in dedup[:5]:
            lines.append(f"- {h}")
        lines.append("")

    # Management quotes (from raw transcript)
    quotes: list[str] = []
    for p in raw_txt_paths:
        quotes.extend(pick_quotes_from_text(p, max_n=4))
        if len(quotes) >= 5:
            break
    if quotes:
        rendered_any = True
        lines.append("### 🗣️ Management quotes (latest concall)")
        lines.append("")
        for q in quotes[:5]:
            lines.append(f"> {q}")
            lines.append("")

    # Analyst probes (Q&A)
    probes: list[str] = []
    for p in raw_txt_paths:
        probes.extend(pick_analyst_questions(p, max_n=4))
        if len(probes) >= 5:
            break
    if probes:
        rendered_any = True
        lines.append("### ❓ Analyst probes — what the Street is worried about")
        lines.append("")
        for q in probes[:5]:
            lines.append(f"> {q}")
            lines.append("")

    if not rendered_any:
        lines.append("_The downloaded documents could be parsed but contained no useful operational/Q&A content._")
        lines.append("")

    # Net assessment summary
    lines.append("### 🧮 Doc-grounded refinement")
    lines.append("")
    lines.append("The above evidence is pulled directly from the most recent concall transcript and/or investor presentation filed by the company. Use it to:")
    lines.append("- Cross-check the headline numbers in the score (Section 1) against management's own guidance")
    lines.append("- Identify if the bull case rests on management's own forward statements or on inferred extrapolation")
    lines.append("- Spot whether analysts on the call are pushing back hard on a thesis (questions with 'why', 'concern', 'pressure', etc.)")
    lines.append("")

    return "\n".join(lines) + "\n"


def inject_section(md_text: str, section: str) -> str:
    """Insert (or replace) section 11 between section 10 and section 12."""
    # Strip any existing "## 11. ..." through next "## 12." to allow re-runs
    md_text = re.sub(
        r"\n## 11\.[^\n]*\n.*?(?=\n## 12\.)",
        "\n",
        md_text,
        flags=re.S,
    )
    # Insert before "## 12."
    if "## 12." in md_text:
        md_text = md_text.replace("## 12.", section + "\n## 12.", 1)
    else:
        # Append at end
        md_text = md_text.rstrip() + "\n\n" + section
    return md_text


def main() -> int:
    if not INDEX.exists():
        print(f"Missing {INDEX}; run fetch_documents.py first.")
        return 1
    index = json.loads(INDEX.read_text(encoding="utf-8"))

    ranked_doc = json.loads(RANKED.read_text(encoding="utf-8"))
    ranked = ranked_doc["ranked"] if isinstance(ranked_doc, dict) else ranked_doc
    by_ticker = {r["ticker"]: r for r in ranked[:15]}

    files = sorted(ANAL_DIR.glob("[0-9][0-9]_*.md"))
    print(f"Found {len(files)} analysis files; {len(index)} index entries.")

    by_idx = {e["ticker"]: e for e in index}

    for f in files:
        m = re.match(r"(\d+)_(.+)\.md$", f.name)
        if not m:
            continue
        rank = int(m.group(1))
        ticker = m.group(2)
        entry = by_idx.get(ticker, {})
        sources = entry.get("sources", []) if entry else []
        parsed = parse_summary(DOCS_DIR / ticker / "SUMMARY.md")
        # Raw text paths for the transcripts/presentations
        raw_paths: list[Path] = []
        for s in sources:
            if not s.get("text"):
                continue
            txt = (DOCS_DIR / ticker / s["filename"]).with_suffix(".txt")
            if txt.exists():
                raw_paths.append(txt)
        company = by_ticker.get(ticker, {}).get("company", ticker)
        section = build_section(rank, ticker, company, sources, parsed, raw_paths)
        md = f.read_text(encoding="utf-8")
        new_md = inject_section(md, section)
        f.write_text(new_md, encoding="utf-8")
        print(f"  [{rank:02d}] {ticker:14s} -> {f.name}  ({len(section)} chars added)")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
