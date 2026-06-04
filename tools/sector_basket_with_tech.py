"""Step 9 - layer technical entry/stop/target levels onto the sector basket.

Reuses the OHLCV + indicator stack from ``add_technical_levels.py`` but
renders the markdown grouped by sector (mirroring ``build_sector_basket.py``).

Inputs
------
* ``data/sector_basket_202605.json``  (from build_sector_basket)
* ``data/regime_card_202605.json``    (for sector thesis)

Outputs
-------
* ``data/sector_basket_202605_tech.json``  enriched per-stock JSON
* ``sector_basket_202605.md``              FINAL master MD (overwrites)

Run::

    python -m tools.sector_basket_with_tech \\
        --in data/sector_basket_202605.json \\
        --regime data/regime_card_202605.json \\
        --out-md sector_basket_202605.md \\
        --out-json data/sector_basket_202605_tech.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

# Force UTF-8 on Windows console so prints with rupee symbol don't crash
try:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
except Exception:  # noqa: BLE001
    pass

# Reuse the well-tested OHLCV + technical_summary helpers
sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_technical_levels import fetch_ohlcv, technical_summary  # noqa: E402

REPO = Path(__file__).resolve().parents[1]


def fmt_lakh(inr: float) -> str:
    if inr >= 1_00_00_000:
        return f"\u20b9{inr/1_00_00_000:.2f} Cr"
    if inr >= 1_00_000:
        return f"\u20b9{inr/1_00_000:.2f} L"
    return f"\u20b9{inr:,.0f}"


def _action_short(buy_action: str) -> str:
    if buy_action.startswith("Buy"):
        return "BUY NOW"
    if buy_action.startswith("Wait reclaim"):
        return "WAIT"
    if buy_action.startswith("Wait"):
        return "WAIT pull"
    return buy_action[:10]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path",
                    default="data/sector_basket_202605.json")
    ap.add_argument("--regime", default="data/regime_card_202605.json")
    ap.add_argument("--out-md", default="sector_basket_202605.md")
    ap.add_argument("--out-json", default="data/sector_basket_202605_tech.json")
    ap.add_argument("--asof", default=None,
                    help="YYYY-MM-DD; defaults to today.")
    ap.add_argument("--skip-tech", action="store_true",
                    help="Reuse existing --out-json (no network).")
    args = ap.parse_args()

    asof = (datetime.strptime(args.asof, "%Y-%m-%d")
            if args.asof else datetime.now())

    basket = json.loads(Path(args.in_path).read_text(encoding="utf-8"))
    picks_by_sector: dict[str, list[dict]] = basket["picks_by_sector"]
    flat: list[dict] = basket["flat"]
    capital_inr = basket["capital_inr"]
    per_sector = basket["per_sector"]

    regime = json.loads(Path(args.regime).read_text(encoding="utf-8"))
    geo_map = {s["sector"]: s["multiplier"] for s in regime["sectors"]}
    thesis_map = {s["sector"]: s.get("thesis", "") for s in regime["sectors"]}

    if args.skip_tech and Path(args.out_json).exists():
        cached = json.loads(Path(args.out_json).read_text(encoding="utf-8"))
        tech_by_tkr = {r["ticker"]: r for r in cached["flat"]}
        for p in flat:
            cache = tech_by_tkr.get(p["ticker"], {})
            p["tech"] = cache.get("tech")
            p["tech_symbol_used"] = cache.get("tech_symbol_used")
            p["tech_asof"] = cache.get("tech_asof")
        print(f"[9] reused tech cache for {sum(1 for p in flat if p.get('tech'))} / {len(flat)} stocks")
    else:
        print(f"[9] fetching OHLCV for {len(flat)} stocks (asof {asof:%Y-%m-%d})")
        for i, p in enumerate(flat, 1):
            tkr = p["ticker"]
            sym, df = fetch_ohlcv(tkr, asof)
            if df is None:
                print(f"  {i:>2}. {tkr:<12} FAIL no OHLCV")
                p["tech"] = None
                p["tech_symbol_used"] = None
                continue
            try:
                p["tech"] = technical_summary(df)
                p["tech_symbol_used"] = sym
                p["tech_asof"] = asof.strftime("%Y-%m-%d")
            except Exception as exc:  # noqa: BLE001
                print(f"  {i:>2}. {tkr:<12} FAIL indicator: {exc}")
                p["tech"] = None
                p["tech_symbol_used"] = sym
                time.sleep(0.4)
                continue
            t = p["tech"]
            try:
                print(f"  {i:>2}. {tkr:<12} {sym:<14} CMP Rs.{t['cmp']:>9.2f}  "
                      f"{t['trend']:<22} stop Rs.{t['stop']:.0f}  "
                      f"T1 Rs.{t['target1']:.0f}  RR {t['rr']:.2f}")
            except Exception:  # noqa: BLE001 - never let logging kill the run
                print(f"  {i:>2}. {tkr:<12} ok (console encoding issue)")
            time.sleep(0.4)

    # Persist enriched JSON
    # Sync tech back into picks_by_sector (JSON load gave us separate dicts)
    tech_by_tkr = {p["ticker"]: p for p in flat}
    for sec, picks in picks_by_sector.items():
        for p in picks:
            src = tech_by_tkr.get(p["ticker"])
            if src is None:
                continue
            p["tech"] = src.get("tech")
            p["tech_symbol_used"] = src.get("tech_symbol_used")
            p["tech_asof"] = src.get("tech_asof")

    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(
        json.dumps({"capital_inr": capital_inr,
                    "per_sector": per_sector,
                    "asof": asof.strftime("%Y-%m-%d"),
                    "picks_by_sector": picks_by_sector,
                    "flat": flat}, indent=2, default=str),
        encoding="utf-8",
    )
    print(f"  wrote {args.out_json}")

    # Build the final markdown
    md: list[str] = []
    md.append(f"# Sector-Driven Basket \u2014 {asof:%d %B %Y}\n")
    md.append(f"**Capital deployed:** {fmt_lakh(capital_inr)}  "
              f"**Per-sector:** {per_sector}  "
              f"**Horizon:** 3-6 months tactical (rolled monthly for F&O)  "
              f"**Bias:** F&O preferred where eligible, cash fallback\n")
    md.append("**Composite formula:** "
              "`quick*0.50 + doc_delta*0.20 + geo*15 + tech*0.15`\n")
    md.append("**User-flagged focus tracks:** Pharma-Generics + "
              "Hospitals/Diagnostics get guaranteed slots even if composite "
              "isn't top-3 (per user note 23-May).\n")
    md.append("---\n")

    # --- Executive summary table ---
    md.append("## Executive summary\n")
    md.append("| Sector | Geo\u00d7 | Picks | Alloc % | Top pick |")
    md.append("|---|---:|---:|---:|---|")
    sec_total: dict[str, float] = {}
    for sec, picks in picks_by_sector.items():
        sec_total[sec] = sum(p["alloc_pct"] for p in picks)
    for sec in sorted(picks_by_sector, key=lambda s: -sec_total[s]):
        picks = picks_by_sector[sec]
        top = picks[0]["ticker"] if picks else "-"
        geo = geo_map.get(sec, 1.0)
        md.append(f"| **{sec}** | {geo:.2f} | {len(picks)} | "
                  f"{sec_total[sec]:.2f}% | {top} |")
    md.append(f"| **TOTAL** | | **{len(flat)}** | **100.00%** | |\n")

    # --- Quick stats ---
    n_fno = sum(1 for p in flat if p.get("fno_eligible"))
    n_cash = len(flat) - n_fno
    n_with_tech = sum(1 for p in flat if p.get("tech"))
    n_buy_now = sum(1 for p in flat if p.get("tech")
                    and p["tech"]["buy_action"].startswith("Buy"))
    n_wait = sum(1 for p in flat if p.get("tech")
                 and p["tech"]["buy_action"].startswith("Wait"))
    n_above_200 = sum(1 for p in flat if p.get("tech")
                      and p["tech"]["above_200"])
    md.append("## Snapshot\n")
    md.append(f"- **F&O eligible:** {n_fno} / {len(flat)}  "
              f"(cash-only: {n_cash})")
    md.append(f"- **Tech coverage:** {n_with_tech} / {len(flat)}")
    md.append(f"- **Buy-now (CMP within \u00b15% of EMA20):** {n_buy_now}")
    md.append(f"- **Wait-for-pullback / wait-for-reclaim:** {n_wait}")
    md.append(f"- **Above 200d SMA (long-term uptrend):** {n_above_200} / "
              f"{n_with_tech}\n")

    # --- Per-sector detail with tech ---
    md.append("## Per-sector picks with technical levels\n")
    for sec in sorted(picks_by_sector, key=lambda s: -sec_total[s]):
        picks = picks_by_sector[sec]
        geo = geo_map.get(sec, 1.0)
        thesis = thesis_map.get(sec, "")
        md.append(f"\n### {sec}  (geo\u00d7 {geo:.2f})\n")
        if thesis:
            md.append(f"> {thesis}\n")
        md.append("| # | Ticker | F&O | Alloc % | Alloc \u20b9 | "
                  "CMP | Trend | RSI | Buy zone | Stop | T1 | RR | Analysis |")
        md.append("|---:|---|:---:|---:|---:|---:|:---|---:|:---|---:|---:|---:|---|")
        for i, p in enumerate(picks, 1):
            fno = "\u2713" if p.get("fno_eligible") else "\u2014"
            t = p.get("tech") or {}
            cmp_ = f"\u20b9{t.get('cmp', 0):.0f}" if t else "n/a"
            trend = t.get("trend", "n/a") if t else "n/a"
            rsi = f"{t.get('rsi', 0):.0f}" if t else "n/a"
            if t:
                ba = t["buy_action"]
                buy_zone = ba
                stop = f"\u20b9{t['stop']:.0f}"
                tgt = f"\u20b9{t['target1']:.0f}"
                rr = f"{t['rr']:.2f}"
            else:
                buy_zone = stop = tgt = rr = "n/a"
            md_link = (f"[md]({p['analysis_md']})" if p.get("analysis_md")
                       else "**MISSING**")
            md.append(
                f"| {i} | **{p['ticker']}** | {fno} | "
                f"{p['alloc_pct']:.2f}% | {fmt_lakh(p['alloc_inr'])} | "
                f"{cmp_} | {trend} | {rsi} | {buy_zone} | "
                f"{stop} | {tgt} | {rr} | {md_link} |"
            )

    # --- Master allocation table ---
    md.append("\n## Master allocation table (sorted by alloc \u2193)\n")
    md.append("| # | Sector | Ticker | F&O | Composite | Alloc % | "
              "Alloc \u20b9 | CMP | Trend | RR |")
    md.append("|---:|---|---|:---:|---:|---:|---:|---:|:---|---:|")
    flat_sorted = sorted(flat, key=lambda x: -x["alloc_pct"])
    for i, p in enumerate(flat_sorted, 1):
        fno = "\u2713" if p.get("fno_eligible") else "\u2014"
        t = p.get("tech") or {}
        cmp_ = f"\u20b9{t.get('cmp', 0):.0f}" if t else "n/a"
        trend = t.get("trend", "n/a") if t else "n/a"
        rr = f"{t.get('rr', 0):.2f}" if t else "n/a"
        md.append(
            f"| {i} | {p['fine_sector']} | **{p['ticker']}** | {fno} | "
            f"{p['sector_pipeline_composite']:.1f} | {p['alloc_pct']:.2f}% | "
            f"{fmt_lakh(p['alloc_inr'])} | {cmp_} | {trend} | {rr} |"
        )

    # --- Entry guidance ---
    md.append("\n## Entry guidance (deploy in waves)\n")
    md.append("Stocks tagged **BUY NOW** can be entered today within "
              "the buy-zone bands. Stocks tagged **WAIT** should be staged "
              "(half on first pullback to EMA20, half if it holds the level "
              "with bullish reversal).\n")
    md.append("| Bucket | Count | Tickers |")
    md.append("|---|---:|---|")
    buy_now = [p for p in flat if p.get("tech")
               and p["tech"]["buy_action"].startswith("Buy")]
    wait_pullback = [p for p in flat if p.get("tech")
                     and p["tech"]["buy_action"].startswith("Wait Rs.")]
    wait_reclaim = [p for p in flat if p.get("tech")
                    and p["tech"]["buy_action"].startswith("Wait reclaim")]
    no_tech = [p for p in flat if not p.get("tech")]
    md.append(f"| **BUY NOW** | {len(buy_now)} | "
              f"{', '.join(p['ticker'] for p in buy_now) or '\u2014'} |")
    md.append(f"| **WAIT pullback to EMA20** | {len(wait_pullback)} | "
              f"{', '.join(p['ticker'] for p in wait_pullback) or '\u2014'} |")
    md.append(f"| **WAIT reclaim of EMA20** | {len(wait_reclaim)} | "
              f"{', '.join(p['ticker'] for p in wait_reclaim) or '\u2014'} |")
    if no_tech:
        md.append(f"| _no tech data_ | {len(no_tech)} | "
                  f"{', '.join(p['ticker'] for p in no_tech)} |")

    # --- Pharma + Hospital focus call-out ---
    md.append("\n## User-flagged focus: Pharma + Hospitals\n")
    pharma = picks_by_sector.get("Pharma - Generics (US)", [])
    hosp = picks_by_sector.get("Hospitals / Diagnostics", [])
    md.append(f"Per user request (23-May), Pharma-Generics and "
              f"Hospitals/Diagnostics are given guaranteed sector slots "
              f"despite not being top-composite sectors. Combined deployment: "
              f"**{sum(p['alloc_pct'] for p in pharma + hosp):.1f}%** "
              f"({len(pharma)} pharma names + {len(hosp)} hospital names).")
    md.append("- **Pharma rationale:** Nifty Pharma +10.15% YTD vs Nifty "
              "-10.85% YTD. Sun, Cipla, Lupin all printed strong Q4 FY26 "
              "(Lupin profit +88%, Sun +26%). US tariff relief granted; "
              "complex generics + biosimilars pipeline.")
    md.append("- **Hospital rationale:** Apollo Q4 PAT +36%, Fortis Q4 PAT "
              "+47% with 21.3% EBITDA margin. Treatment volume + ARPOB both "
              "rising; capex cycle behind so FCF inflecting.\n")

    # --- Risk + execution notes ---
    md.append("## Execution rules\n")
    md.append("1. **Stagger entries over 5-7 trading days** \u2014 don't "
              "deploy all \u20b910 L on day-1.")
    md.append("2. **Honour stops on EOD close basis** (not intraday wicks).")
    md.append("3. **F&O sizing:** lot value typically \u20b910-15 L. With "
              "\u20b910 L capital and SPAN+exposure ~20%, **maximum 5 lots "
              "across the basket** at any time \u2014 the rest must be cash. "
              "Most picks above are cash names anyway.")
    md.append("4. **Re-check weekly** \u2014 if 3 stops trigger same week, "
              "halve remaining exposure pending regime re-read.")
    md.append("5. **F&O rollover** if held into expiry: only roll if "
              "thesis intact + basis <0.3% (annualised <4%).\n")

    # --- Re-evaluation triggers ---
    md.append("## Re-evaluation triggers\n")
    md.append("- **Brent >$130 / Hormuz fully closed:** defence/upstream "
              "+0.05; OMC down further")
    md.append("- **US-India deal renegotiated upward (>15% tariffs):** "
              "IT services downgrade; pharma may also see pressure")
    md.append("- **Monsoon >100% LPA:** FMCG-rural + Agrochem upgrade")
    md.append("- **RBI rate-cut path stalled:** NBFC / housing finance down")
    md.append("- **US biosimilar policy shift:** Pharma multipliers re-rated")
    md.append("- **Major hospital regulatory cap (NPPA/Ayushman tariff):** "
              "Hospitals down\n")

    # --- Footer ---
    md.append("\n---\n")
    md.append(f"_Generated {asof:%d %B %Y %H:%M} \u2014 sector pipeline v1.0_  ")
    md.append("_Composite components: quick-score (50%), doc-evidence delta "
              "(20%), geo-regime multiplier (15 pt scale), tech setup (15%)._  ")
    md.append("_Sources: screener.in fundamentals, yfinance OHLCV, "
              "deep-dive concall/AR reads, May-2026 macro regime card._  ")
    md.append("**This is research, not financial advice.**")

    Path(args.out_md).write_text("\n".join(md), encoding="utf-8")
    print(f"  wrote {args.out_md}")
    print(f"[9] DONE  capital Rs.{capital_inr:,.0f}  picks {len(flat)}  "
          f"tech {n_with_tech}/{len(flat)}  F&O {n_fno}/{len(flat)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
