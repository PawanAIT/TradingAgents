"""
Prepare a Copilot research bundle.

Pipeline:
  1. Run ``copilot_runner.collect_data.collect`` to fetch yfinance data into
     ``out/<TICKER>_<DATE>/data_pack.md`` + ``data_pack.json`` + ``manifest.json``.
  2. Generate a ``runbook.md`` that inlines all 12 role prompts from
     ``copilot_runner/prompts/`` so a single Copilot CLI session has every
     instruction in front of it.
  3. Generate an ``ANALYSIS.md`` template with a completion checklist and
     placeholder section headers, ready for Copilot to fill in.

Usage:
    python -m copilot_runner.prepare_research --ticker DSSL.NS --date 2026-05-06
    python -m copilot_runner.prepare_research --ticker AAPL --date 2026-05-06 --out reports/AAPL
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from .collect_data import collect, DEFAULT_STALENESS_DAYS

PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"

# Ordered list: (filename in prompts/, section number in ANALYSIS.md, role label)
ROLES: list[tuple[str, int, str]] = [
    ("analyst_market.md",        1,  "Market Analyst (Technical)"),
    ("analyst_sentiment.md",     2,  "Sentiment Analyst (News-proxy)"),
    ("analyst_news.md",          3,  "News Analyst"),
    ("analyst_fundamentals.md",  4,  "Fundamentals Analyst"),
    ("researcher_bull.md",       5,  "Bull Researcher"),
    ("researcher_bear.md",       6,  "Bear Researcher"),
    ("manager_research.md",      7,  "Research Manager"),
    ("trader.md",                8,  "Trader Agent"),
    ("risk_aggressive.md",       9,  "Risk Management - Aggressive"),
    ("risk_conservative.md",     9,  "Risk Management - Conservative"),
    ("risk_neutral.md",          9,  "Risk Management - Neutral"),
    ("manager_portfolio.md",     10, "Portfolio Manager (FINAL DECISION)"),
]


def _read_prompt(name: str) -> str:
    return (PROMPTS_DIR / name).read_text(encoding="utf-8")


def _build_runbook(manifest: dict) -> str:
    lines = []
    lines.append(f"# Copilot Runbook - {manifest['ticker_used']} on {manifest['actual_data_date']}")
    lines.append("")
    lines.append("> **Audience:** GitHub Copilot CLI (or any Claude/Anthropic chat agent) "
                 "acting as the LLM brain of the TradingAgents framework. You play **every** "
                 "role below in sequence and write your output into `ANALYSIS.md` (next to "
                 "this file). You may not skip sections.")
    lines.append("")
    lines.append("## How to use this runbook")
    lines.append("")
    lines.append("1. Read `data_pack.md` end-to-end first. That is your source of truth.")
    lines.append("2. Read `manifest.json` for symbol/date resolution metadata.")
    lines.append("3. For each role section below (in order), write the corresponding section "
                 "into `ANALYSIS.md`, following the **Required output structure** in each prompt verbatim.")
    lines.append("4. Tick the matching checkbox in `ANALYSIS.md`'s **Completion Checklist** as you go.")
    lines.append("5. The Portfolio Manager's section is the only one that ends with "
                 "`FINAL TRANSACTION PROPOSAL: **<RATING>**`; downstream tooling greps for it.")
    lines.append("6. When done, run `python -m copilot_runner.validate_analysis --dir <this-folder>` "
                 "to check completeness.")
    lines.append("")
    lines.append("## Run metadata (verbatim from manifest.json)")
    lines.append("")
    lines.append("```json")
    lines.append(json.dumps(manifest, indent=2, default=str))
    lines.append("```")
    lines.append("")
    lines.append("---")
    lines.append("")

    last_section = -1
    for fname, section_num, label in ROLES:
        if section_num != last_section:
            lines.append(f"# Section {section_num}: {label.split(' - ')[0] if ' - ' in label else label}")
            lines.append("")
            last_section = section_num
        lines.append(f"## Role: {label}")
        lines.append("")
        lines.append(f"<!-- prompt: copilot_runner/prompts/{fname} -->")
        lines.append("")
        lines.append(_read_prompt(fname))
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)


def _build_analysis_template(manifest: dict) -> str:
    lines = []
    lines.append(f"# TradingAgents Analysis - {manifest['ticker_used']}")
    lines.append(f"**Trade date:** {manifest['actual_data_date']} "
                 f"(requested {manifest['trade_date_requested']}) - "
                 f"**Symbol used:** {manifest['ticker_used']} "
                 f"(requested {manifest['ticker_requested']})")
    lines.append("**LLM provider:** GitHub Copilot CLI / Claude (acting as every agent)")
    lines.append("**Data source:** yfinance via the TradingAgents data layer "
                 "(see `data_pack.md` and `manifest.json`).")
    lines.append("")
    lines.append("> :warning: This is a research / educational simulation of the TradingAgents "
                 "multi-agent framework with a manual LLM. Not financial advice.")
    lines.append("")
    lines.append("## Completion Checklist")
    lines.append("")
    lines.append("- [ ] 1. Market Analyst (Technical) completed")
    lines.append("- [ ] 2. Sentiment Analyst (News-proxy) completed")
    lines.append("- [ ] 3. News Analyst completed")
    lines.append("- [ ] 4. Fundamentals Analyst completed")
    lines.append("- [ ] 5. Bull Researcher completed")
    lines.append("- [ ] 6. Bear Researcher completed")
    lines.append("- [ ] 7. Research Manager synthesis completed")
    lines.append("- [ ] 8. Trader proposal completed (with `FINAL TRANSACTION PROPOSAL` line)")
    lines.append("- [ ] 9. Risk team (aggressive + conservative + neutral) completed")
    lines.append("- [ ] 10. Portfolio Manager final decision completed (with `FINAL TRANSACTION PROPOSAL` line)")
    lines.append("- [ ] Final rating is exactly one of: Buy, Overweight, Hold, Underweight, Sell")
    lines.append("- [ ] Final decision cites at least 5 concrete facts from `data_pack.md`")
    lines.append("- [ ] News-feed gap (if any) is acknowledged in the News Analyst AND Portfolio Manager sections")
    lines.append("")
    lines.append("---")
    lines.append("")
    headers = [
        ("## 1. Market Analyst (Technical) - Report",
         "_Fill in per `runbook.md` Section 1._"),
        ("## 2. Sentiment Analyst (News-proxy) - Report",
         "_Fill in per `runbook.md` Section 2._"),
        ("## 3. News Analyst - Report",
         "_Fill in per `runbook.md` Section 3._"),
        ("## 4. Fundamentals Analyst - Report",
         "_Fill in per `runbook.md` Section 4._"),
        ("## 5. Bull Researcher - Argument",
         "_Fill in per `runbook.md` Section 5._"),
        ("## 6. Bear Researcher - Argument",
         "_Fill in per `runbook.md` Section 6._"),
        ("## 7. Research Manager - Synthesis",
         "_Fill in per `runbook.md` Section 7. Recommendation must be Buy/Overweight/Hold/Underweight/Sell._"),
        ("## 8. Trader Agent - Proposal",
         "_Fill in per `runbook.md` Section 8. Must end with `FINAL TRANSACTION PROPOSAL: **BUY/HOLD/SELL**`._"),
        ("## 9. Risk Management Team - Debate",
         "_Three sub-sections: aggressive, conservative, neutral. Fill in per `runbook.md` Section 9._"),
        ("## 10. Portfolio Manager - FINAL DECISION",
         "_Fill in per `runbook.md` Section 10. Must end with `FINAL TRANSACTION PROPOSAL: **<RATING>**`._"),
    ]
    for header, hint in headers:
        lines.append(header)
        lines.append("")
        lines.append(hint)
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Appendix - Data integrity notes")
    lines.append("")
    lines.append("_Note any quirks discovered while reading `data_pack.md` (suspicious yfinance "
                 "fields, stale bars, missing news, fallback symbol resolution, etc.)._")
    lines.append("")
    return "\n".join(lines)


def prepare(
    ticker: str,
    trade_date: str,
    fallback: Optional[str],
    out_dir: Path,
    staleness_days: int = DEFAULT_STALENESS_DAYS,
) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = collect(ticker, trade_date, fallback, out_dir, staleness_days)

    runbook_path = out_dir / "runbook.md"
    runbook_path.write_text(_build_runbook(manifest), encoding="utf-8")

    analysis_path = out_dir / "ANALYSIS.md"
    if not analysis_path.exists():
        analysis_path.write_text(_build_analysis_template(manifest), encoding="utf-8")
    else:
        # Don't clobber a partially-written analysis from a prior session.
        print(f"[prepare] ANALYSIS.md already exists at {analysis_path} - left untouched.")

    # Update manifest with the new files.
    manifest["files"].update({
        "runbook": "runbook.md",
        "analysis": "ANALYSIS.md",
    })
    manifest["prepared_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, default=str), encoding="utf-8"
    )

    return manifest


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ticker", required=True)
    p.add_argument("--fallback", default=None)
    p.add_argument("--date", required=True, help="Trade date YYYY-MM-DD")
    p.add_argument("--out", default=None,
                   help="Output directory. Default: copilot_runner/out/<TICKER>_<DATE>/")
    p.add_argument("--staleness-days", type=int, default=DEFAULT_STALENESS_DAYS)
    a = p.parse_args()

    if a.out is None:
        safe = a.ticker.replace(".", "_").replace("/", "_")
        out_dir = Path(__file__).resolve().parent / "out" / f"{safe}_{a.date}"
    else:
        out_dir = Path(a.out)

    manifest = prepare(a.ticker, a.date, a.fallback, out_dir, a.staleness_days)

    print()
    print("=" * 70)
    print("Copilot research bundle ready.")
    print("=" * 70)
    for label, key in [("Data pack (md)", "data_pack_md"),
                       ("Data pack (json)", "data_pack_json"),
                       ("Runbook", "runbook"),
                       ("Analysis template", "analysis")]:
        print(f"  {label:20s} {out_dir / manifest['files'][key]}")
    print(f"  {'Manifest':20s} {out_dir / 'manifest.json'}")
    print()
    print("Next: in your GitHub Copilot CLI session, ask:")
    print(f'  "Run the TradingAgents runbook in {out_dir} and complete ANALYSIS.md."')
    print()


if __name__ == "__main__":
    main()
