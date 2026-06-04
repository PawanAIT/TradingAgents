"""
Validate that an ANALYSIS.md produced from the Copilot runbook is structurally
complete.

Checks (in order):
  1. All required section headers are present.
  2. Each section is non-empty (> N words of substantive content).
  3. The Completion Checklist has every box ticked.
  4. The Trader section ends with `FINAL TRANSACTION PROPOSAL: **<BUY|HOLD|SELL>**`.
  5. The Portfolio Manager section ends with the same line and uses one of the
     5 PortfolioRating values from `tradingagents/agents/schemas.py`.
  6. The actual data date from manifest.json is mentioned somewhere in
     ANALYSIS.md (so the analyst can't silently use a stale bar).

Exit code 0 if all checks pass, 1 otherwise. Prints a structured report.

Usage:
    python -m copilot_runner.validate_analysis --dir copilot_runner/out/DSSL_NS_2026-05-06
    python -m copilot_runner.validate_analysis --path .../ANALYSIS.md
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_HEADERS = [
    "## 1. Market Analyst (Technical) - Report",
    "## 2. Sentiment Analyst (News-proxy) - Report",
    "## 3. News Analyst - Report",
    "## 4. Fundamentals Analyst - Report",
    "## 5. Bull Researcher - Argument",
    "## 6. Bear Researcher - Argument",
    "## 7. Research Manager - Synthesis",
    "## 8. Trader Agent - Proposal",
    "## 9. Risk Management Team - Debate",
    "## 10. Portfolio Manager - FINAL DECISION",
]

# Per PortfolioRating + TraderAction enums in tradingagents/agents/schemas.py.
PORTFOLIO_RATINGS = {"Buy", "Overweight", "Hold", "Underweight", "Sell"}
TRADER_ACTIONS = {"BUY", "HOLD", "SELL"}

MIN_SECTION_WORDS = 30  # substantive content threshold


def _split_sections(text: str) -> dict[str, str]:
    """Split markdown by ``## `` headers; return {header: body}."""
    parts = re.split(r"^(## .+?)$", text, flags=re.MULTILINE)
    out: dict[str, str] = {}
    # parts = [preamble, header1, body1, header2, body2, ...]
    for i in range(1, len(parts) - 1, 2):
        out[parts[i].strip()] = parts[i + 1].strip()
    return out


def validate(analysis_path: Path, manifest_path: Path | None = None) -> tuple[bool, list[dict]]:
    findings: list[dict] = []
    text = analysis_path.read_text(encoding="utf-8")
    sections = _split_sections(text)

    # 1. Required headers.
    missing = [h for h in REQUIRED_HEADERS if h not in sections]
    if missing:
        findings.append({"severity": "error", "check": "required_headers",
                         "detail": f"Missing headers: {missing}"})

    # 2. Section content non-empty.
    placeholder_re = re.compile(r"_Fill in per `runbook\.md`", re.IGNORECASE)
    for h in REQUIRED_HEADERS:
        body = sections.get(h, "")
        words = len(re.findall(r"\w+", body))
        if placeholder_re.search(body):
            findings.append({"severity": "error", "check": "section_unfilled",
                             "detail": f"Section still contains placeholder: {h!r}"})
        elif words < MIN_SECTION_WORDS:
            findings.append({"severity": "error", "check": "section_too_short",
                             "detail": f"{h!r} has only {words} words "
                                       f"(need >= {MIN_SECTION_WORDS})"})

    # 3. Completion Checklist boxes (only the top-level "## Completion
    #    Checklist" section - other in-section checklists like the News
    #    Analyst's "Verify-before-acting checklist" are intentionally
    #    unticked action items for the user, not workflow gates).
    checklist_body = sections.get("## Completion Checklist", "")
    unticked = re.findall(r"-\s*\[\s*\]\s*(.+)", checklist_body)
    if unticked:
        findings.append({"severity": "error", "check": "checklist",
                         "detail": f"{len(unticked)} unticked Completion Checklist items: "
                                   f"{unticked[:5]}{'...' if len(unticked) > 5 else ''}"})

    # 4 + 5. FINAL TRANSACTION PROPOSAL lines.
    trader_body = sections.get("## 8. Trader Agent - Proposal", "")
    pm_body = sections.get("## 10. Portfolio Manager - FINAL DECISION", "")
    fp_re = re.compile(r"FINAL TRANSACTION PROPOSAL:\s*\*\*(BUY|HOLD|SELL)\*\*", re.IGNORECASE)
    if not fp_re.search(trader_body):
        findings.append({"severity": "error", "check": "trader_final_line",
                         "detail": "Trader section missing the trailing "
                                   "`FINAL TRANSACTION PROPOSAL: **BUY/HOLD/SELL**` line."})
    if not fp_re.search(pm_body):
        findings.append({"severity": "error", "check": "pm_final_line",
                         "detail": "Portfolio Manager section missing the trailing "
                                   "`FINAL TRANSACTION PROPOSAL: **BUY/HOLD/SELL**` line."})

    # PortfolioRating must appear after **Rating:** in PM section.
    rating_re = re.compile(r"\*\*Rating:\*\*\s*(\w+)")
    m = rating_re.search(pm_body)
    if m:
        if m.group(1) not in PORTFOLIO_RATINGS:
            findings.append({"severity": "error", "check": "pm_rating_enum",
                             "detail": f"PM rating {m.group(1)!r} is not in "
                                       f"{sorted(PORTFOLIO_RATINGS)}"})
    else:
        findings.append({"severity": "warning", "check": "pm_rating_field",
                         "detail": "Portfolio Manager section has no `**Rating:**` line."})

    # 6. Manifest date acknowledgement.
    if manifest_path and manifest_path.exists():
        m_data = json.loads(manifest_path.read_text(encoding="utf-8"))
        actual_date = m_data.get("actual_data_date")
        used_symbol = m_data.get("ticker_used")
        if actual_date and actual_date not in text:
            findings.append({"severity": "warning", "check": "data_date_ack",
                             "detail": f"Actual data date {actual_date!r} from manifest "
                                       "is not mentioned in ANALYSIS.md."})
        if used_symbol and used_symbol not in text:
            findings.append({"severity": "warning", "check": "used_symbol_ack",
                             "detail": f"Used symbol {used_symbol!r} from manifest "
                                       "is not mentioned in ANALYSIS.md."})

    ok = not any(f["severity"] == "error" for f in findings)
    return ok, findings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--dir", help="Directory containing ANALYSIS.md and manifest.json")
    g.add_argument("--path", help="Direct path to ANALYSIS.md")
    a = p.parse_args()

    if a.dir:
        d = Path(a.dir)
        analysis = d / "ANALYSIS.md"
        manifest = d / "manifest.json"
    else:
        analysis = Path(a.path)
        manifest = analysis.parent / "manifest.json"

    if not analysis.exists():
        print(f"ERROR: {analysis} not found", file=sys.stderr)
        sys.exit(2)

    ok, findings = validate(analysis, manifest if manifest.exists() else None)

    print(f"Validating: {analysis}")
    if not findings:
        print("  PASS - all checks satisfied.")
        sys.exit(0)
    for f in findings:
        sev = f["severity"].upper()
        print(f"  [{sev}] {f['check']}: {f['detail']}")
    print()
    print("RESULT:", "PASS (with warnings)" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
