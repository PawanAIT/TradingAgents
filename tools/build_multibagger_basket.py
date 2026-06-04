"""Assemble the multibagger smid-cap basket master MD with technical entry overlay.

Inputs
------
* ``data/multibagger_ranked.json`` (from ``tools.score_multibagger``)

Outputs
-------
* ``data/multibagger_basket_202605.json``  - enriched per-stock JSON with tech
* ``multibagger_basket_202605.md``         - FINAL master MD (overwrites)

Run::

    python -m tools.build_multibagger_basket
    # or to skip the network and rebuild MD from cached tech JSON:
    python -m tools.build_multibagger_basket --skip-tech
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
except Exception:  # noqa: BLE001
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_technical_levels import fetch_ohlcv, technical_summary  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
TOP_N = 30

# Subagent thesis blurbs - lifted verbatim from the 17 Opus 4.7 deep-dives
# Format: ticker -> dict(call, scenarios, risks)
SUBAGENT_THESIS: dict[str, dict] = {
    "RRKABEL": {
        "call": "BUY",
        "scenarios": "+54% base / +171% bull / -40% bear",
        "risks": "Copper-cycle reversal; Polycab/KEI share-defence price war; FY26 CFO/PAT 0.60 must mean-revert in FY27; P/E 44 leaves no margin for execution slip.",
    },
    "EMMVEE": {
        "call": "BUY",
        "scenarios": "+150% base / +300% bull",
        "risks": "Chinese module dumping + BCD/ALMM dilution; WC blowup (debtor 30->50d, FCF -Rs.440 Cr despite Rs.1,082 Cr PAT); TOPCon->HJT tech obsolescence; CPSU receivable stretch; aggressive rev-rec on 4.5 GW multi-year cell order; promoter lock-in expiry Nov-26. PAT 37x in 2 yrs (Rs.29->Rs.1,082 Cr); ROCE 7%->45%; post-IPO net-cash.",
    },
    "CEMPRO": {
        "call": "BUY (accumulate on weakness, 3.5-4.0% sizing)",
        "scenarios": "+55% base / +88% bull / -22% bear (~16% CAGR base)",
        "risks": "Adani group governance overhang / Hindenburg-style contagion; post-election infra capex pause hitting FY28 revenue; Adani-related-party receivables blow-up risk despite current -110 day CCC. Numbers pass every EPC stress-test: CFO/PAT 3y=1.13, net D/E 0.24, ROCE 34%, order book 2.4x sales. **Inst-exit flag is a false positive caused by the Adani open-offer in Jun-2025 absorbing FII/DII stakes into promoter holding 46.64%->67.46%.**",
    },
    "FORCEMOT": {
        "call": "BUY (cash-only sleeve, not in F&O)",
        "scenarios": "+45% base / +103% bull / +165% multibagger-case",
        "risks": "Mercedes/BMW contract migration to in-house EV platforms (binary tail risk); premium SUV crowding (Thar/Jimny/Sierra-EV) capping Gurkha; CV cyclicality on Traveller; valuation already extended after 144% 3y CAGR.",
    },
    "SYRMA": {
        "call": "BUY (cash-only)",
        "scenarios": "+50% base / +130-170% bull",
        "risks": "Valuation (P/E 62x / P/B 7x); promoter trim -5ppt in 3y; customer-concentration opacity; debtor-day pressure (142 in FY25); Dixon/Kaynes pricing aggression on consumer EMS.",
    },
    "ACE": {
        "call": "BUY",
        "scenarios": "+74% prob-weighted (bull 2.5x, base +81%, bear -18%)",
        "risks": "Post-election capex pause; inventory build creep (83->100 days); Rs.1,275 Cr cash hoard with 0% FY26 payout (M&A overpay risk); Chinese tower-crane import pressure. Stock_1y_negative resolved as post-rally mean reversion - Q4FY26 sales +7% YoY at 17% OPM confirms fundamentals intact.",
    },
    "ENGINERSIN": {
        "call": "BUY (defensive 2x doubler, not hypergrowth)",
        "scenarios": "~2x in 3y (+25% CAGR base / +50% CAGR bull)",
        "risks": "PSU OFS/disinvestment overhang; govt-mandated low margins on strategic projects; petrochem capex cycle peaking by FY28-29; 35% of FY26 PAT is treasury income. **Key correction:** actual P/E is 17.6x (not ~30x as briefed) - rerating asymmetry is BETTER than briefed.",
    },
    "NUVAMA": {
        "call": "BUY (cash-only)",
        "scenarios": "+90-110% base / +200-300% bull / -20% bear",
        "risks": "PAG promoter pledge 62.8% + PE exit overhang; capital-markets cycle hitting AUM-linked recurring fees; new-entrant competition (Jio/Bajaj/fintech) compressing yields.",
    },
    "ECLERX": {
        "call": "BUY (cash-only)",
        "scenarios": "+78% to +103% (base +85% prob-weighted)",
        "risks": "AI auto-completing derivatives ops & KYC workflows; top-5 client concentration ~45-50%; NPRM offshore restrictions; USD-INR hedge cycling.",
    },
    "CONCORDBIO": {
        "call": "BUY (delivery only)",
        "scenarios": "+50-60% base / +125% bull (5y target ~150-250%)",
        "risks": "US Tacrolimus generic pricing erosion; Chinese/Indian fermentation competitor entry on immunosuppressants; single-site FDA inspection risk on Dholka. Sizing 2.5-4%, Rs.880 hard stop, 3-5y horizon.",
    },
    "BLS": {
        "call": "HOLD (accumulation bias Rs.240-250, upgrade after FY26 AR)",
        "scenarios": "+120-180% / 5y bull +550-800%",
        "risks": "Undisclosed governance event behind FII -4.79pts exit; iDATA/acquisition integration (Rs.1,100 Cr M&A in FY25, borrowings 31->431 Cr); OPM compression 33%->25%; concall/AR diligence unfinished. Cash-only.",
    },
    "JYOTICNC": {
        "call": "HOLD (staged 2-3% pilot at Rs.640-680)",
        "scenarios": "+57% prob-weighted (~16% CAGR); bull +170%, bear -33%",
        "risks": "Working-capital days ballooned 112->203 (not yet reversing); order intake decelerated +5.5% YTD vs +26% FY25; defence order pace post Op-Sindoor normalising; 8.3x P/B leaves no valuation cushion.",
    },
    "TARIL": {
        "call": "BUY (Overweight, 3-5% sizing, hard stop Rs.220)",
        "scenarios": "+90% base (~24% CAGR) / +200% bull",
        "risks": "FY27 OCF fails to normalise (WC trap on -Rs.105 Cr FY26 OCF vs Rs.272 Cr NP); Chinese transformer imports if BIS protection diluted; Discom payment-cycle deterioration; promoter dilution resumes from 64.36% floor. Institutional exit explained by FY26 cashflow optics + peer rotation, NOT thesis damage - 5y profit CAGR 106%, OPM re-rated to 15%+, capex cycle just completed.",
    },
    "CGCL": {
        "call": "BUY at CMP Rs.191 (TIER 2 BUILD - upgraded from TIER 3 WATCH)",
        "scenarios": "~120% base / 150% bull (~2.2x in 3y)",
        "risks": "Construction+MSME asset-quality cycle; NIM compression from rate cuts + gold competition; diversification discount caps re-rating vs pure-plays. **Hygiene flags reversed:** OPM 22-30% (not <5%); GNPA 0.9% improving; promoter -10pp was Rs.2,000 Cr QIP endorsed by FII+5pp / DII+6pp.",
    },
    "EMCURE": {
        "call": "HOLD at CMP Rs.1,714 (accumulate on dips Rs.1,400-1,500)",
        "scenarios": "+31% base / +98% bull / +189% blue-sky (prob-weighted ~1.4-1.5x)",
        "risks": "Bain Capital secondary-block overhang (2026-28); India gynae growth deceleration to 8-10%; CFO/OP slippage 107%->70% on M&A integration. Cash-only.",
    },
    "TBOTEK": {
        "call": "HOLD (preferred entry Rs.950-1,050, cash-only)",
        "scenarios": "+130-190% bull / -30% bear (base ~25% IRR)",
        "risks": "Earnings-quality flags (853 debtor-days + capitalised interest); -13pp FII exit in 18m; Classic Vacations integration margin drag; multi-homing weakens 'network effect' claim. Wait for Q4 FY26 print.",
    },
    "CHALET": {
        "call": "HOLD (accumulate Rs.720-760, stop Rs.630)",
        "scenarios": "+70-90% base / +120-150% bull (not a clean 3x)",
        "risks": "Promoter pledged 31.9% + K Raheja RPT lineage; Mumbai concentration / Powai underperformance; hotel cycle peak risk FY27-28 + new-supply hitting FY29; Marriott franchise renegotiation; full valuation (P/E 27 / P/B 4.7) on cyclically-elevated TTM earnings.",
    },
}

# Pre-existing MDs (13 names) - lighter blurbs derived from rank data alone
PREEXISTING_BLURBS: dict[str, dict] = {
    "HBLENGINE": {
        "call": "BUY (review existing 309_HBLENGINE.md)",
        "scenarios": "Sales 3y +17%, Profit 3y +48%, TTM PAT +148%; ROCE 27%, OPM 35%",
        "risks": "P/B 10.8x = no valuation cushion; sales QoQ -28% needs Q1 FY27 verification.",
    },
    "NATCOPHARM": {
        "call": "BUY (review existing 096_NATCOPHARM.md)",
        "scenarios": "Pharma generics with US complex pipeline; tailwind sector 1.20x",
        "risks": "US generic pricing erosion; FDA inspection cycle; concentrated portfolio.",
    },
    "APARINDS": {
        "call": "BUY (review existing 104_APARINDS.md)",
        "scenarios": "Capital goods with conductor + cable export tailwind",
        "risks": "Copper cycle; T&D capex pause risk; thin OPM band.",
    },
    "PREMIERENE": {
        "call": "WATCH ONLY (anti-froth: P/B 12.7 -> -10pts penalty)",
        "scenarios": "Solar manufacturing tailwind but valuation already extreme",
        "risks": "P/B 12.7x with no margin for execution slip; Chinese module dumping; ALMM dilution.",
    },
    "CAPLIPOINT": {
        "call": "BUY (review existing 303_CAPLIPOINT.md)",
        "scenarios": "Pharma generics LATAM-focused; differentiated portfolio",
        "risks": "LATAM FX volatility; FDA inspection cycle; small-base growth slowdown.",
    },
    "KALYANKJIL": {
        "call": "BUY (review existing 17_KALYANKJIL.md + 17a peer comparison + 076_KALYANKJIL.md)",
        "scenarios": "Retail-jewellery formalisation tailwind; FOCO model expansion",
        "risks": "Gold price volatility; competitor expansion (Titan/Joyalukkas); store productivity ramp.",
    },
    "ACUTAAS": {
        "call": "WATCH ONLY (anti-froth: P/B 14.6 -> -10pts penalty)",
        "scenarios": "Pharma CDMO/specialty intermediates",
        "risks": "P/B 14.6x leaves no valuation cushion; single-plant FDA risk; client concentration.",
    },
    "NEULANDLAB": {
        "call": "BUY (review existing 113_NEULANDLAB.md)",
        "scenarios": "Pharma CDMO/CRO with US client wins",
        "risks": "Lumpy revenue from client milestones; FDA inspection cycle; capex absorption.",
    },
    "POLYMED": {
        "call": "BUY (review existing 307_POLYMED.md)",
        "scenarios": "Medical devices / consumables - hospital-tailwind sector 1.25x",
        "risks": "Hospital capex cycle; import-substitution PLI dependency; FX on raw material.",
    },
    "ZENTEC": {
        "call": "BUY (review existing 310_ZENTEC.md)",
        "scenarios": "Defence-tech sub-segment - tailwind sector 1.30x",
        "risks": "Order lumpiness; DRDO/MoD payment cycles; tech-transfer execution.",
    },
    "PGEL": {
        "call": "BUY (review existing 202_PGEL.md)",
        "scenarios": "Consumer durables EMS with appliance OEM client wins",
        "risks": "Customer concentration on top-3 brand OEMs; ODM->ODM margin compression.",
    },
    "WELCORP": {
        "call": "BUY (review existing 194_WELCORP.md)",
        "scenarios": "Steel pipes - infra capex tailwind + export pipeline orders",
        "risks": "Steel cycle; export tariff risk (US Section 232 review); WIP backlog convertibility.",
    },
    "INOXWIND": {
        "call": "BUY (review existing 109_INOXWIND.md)",
        "scenarios": "Wind turbine maker - renewable tailwind sector 1.25x; record order book",
        "risks": "Execution risk on multi-year order book; promoter pledge history; SBI/lender concentration.",
    },
}


def resolve_deepdive_path(ticker: str) -> str | None:
    """Find the deep-dive MD path for a ticker (MB_*.md preferred; else *_TICKER.md)."""
    candidates = list((REPO / "analyses_topmcap").glob(f"MB_{ticker}.md"))
    if candidates:
        return f"analyses_topmcap/{candidates[0].name}"
    candidates = list((REPO / "analyses_topmcap").glob(f"*_{ticker}.md"))
    if candidates:
        return f"analyses_topmcap/{candidates[0].name}"
    candidates = list((REPO / "analyses").glob(f"*_{ticker}.md"))
    if candidates:
        return f"analyses/{candidates[0].name}"
    return None


def short_action(buy_action: str) -> str:
    if buy_action.startswith("Buy"):
        return "BUY NOW"
    if buy_action.startswith("Wait reclaim"):
        return "RECLAIM"
    if buy_action.startswith("Wait"):
        return "WAIT pull"
    return buy_action[:10]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", default="data/multibagger_ranked.json")
    ap.add_argument("--out-md", default="multibagger_basket_202605.md")
    ap.add_argument("--out-json", default="data/multibagger_basket_202605.json")
    ap.add_argument("--top-n", type=int, default=TOP_N)
    ap.add_argument("--asof", default=None)
    ap.add_argument("--skip-tech", action="store_true",
                    help="Reuse existing --out-json (no network).")
    args = ap.parse_args()

    asof = (datetime.strptime(args.asof, "%Y-%m-%d")
            if args.asof else datetime.now())

    ranked = json.loads((REPO / args.in_path).read_text(encoding="utf-8"))
    stocks = ranked["stocks"][:args.top_n]
    print(f"[I] top-{len(stocks)} multibagger candidates loaded from {args.in_path}")

    out_json = REPO / args.out_json
    out_json.parent.mkdir(parents=True, exist_ok=True)

    if args.skip_tech and out_json.exists():
        enriched = json.loads(out_json.read_text(encoding="utf-8"))
        print(f"[I] reusing cached tech JSON ({len(enriched)} rows)")
    else:
        enriched = []
        for i, r in enumerate(stocks, 1):
            ticker = r["ticker"]
            dd = resolve_deepdive_path(ticker)
            row = dict(r)
            row["deepdive_path"] = dd
            sym, df = fetch_ohlcv(ticker, asof)
            if df is None:
                print(f"  {i:>2}. {ticker:<14} FAIL  no clean OHLCV")
                row["tech"] = None
                row["tech_symbol_used"] = None
            else:
                try:
                    t = technical_summary(df)
                    row["tech"] = t
                    row["tech_symbol_used"] = sym
                    print(f"  {i:>2}. {ticker:<14} {sym:<14} CMP Rs.{t['cmp']:>8.1f}  "
                          f"{t['ma_tag']:<14} {t['rsi_tag']:<10} {t['trend']:<22} "
                          f"stop Rs.{t['stop']:.0f}  T1 Rs.{t['target1']:.0f}  RR {t['rr']:.1f}")
                except Exception as exc:  # noqa: BLE001
                    print(f"  {i:>2}. {ticker:<14} FAIL  indicator calc: {exc}")
                    row["tech"] = None
                    row["tech_symbol_used"] = sym
            row["tech_asof"] = asof.strftime("%Y-%m-%d")
            enriched.append(row)
            time.sleep(0.4)
        out_json.write_text(json.dumps(enriched, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  wrote {out_json}")

    write_master_md(enriched, REPO / args.out_md, asof)
    print(f"  wrote {REPO / args.out_md}")
    return 0


def _fmt_money(x: float | None) -> str:
    if x is None:
        return "-"
    if x >= 10000:
        return f"Rs.{x:,.0f}"
    if x >= 100:
        return f"Rs.{x:.0f}"
    return f"Rs.{x:.1f}"


def _md_link(label: str, dd: str | None) -> str:
    if not dd:
        return label
    return f"[{label}]({dd})"


def write_master_md(rows: list[dict], out_path: Path, asof: datetime) -> None:
    tier1 = [r for r in rows if r["multibagger"]["tier"] == "TIER 1 HIGH"]
    tier2 = [r for r in rows if r["multibagger"]["tier"] == "TIER 2 MEDIUM"]
    tier3 = [r for r in rows if r["multibagger"]["tier"] == "TIER 3 WATCH"]
    rejects = [r for r in rows if r["multibagger"]["tier"] == "REJECT"]

    n_buy_now = sum(1 for r in rows if r["tech"] and r["tech"]["buy_action"].startswith("Buy"))
    n_wait = sum(1 for r in rows if r["tech"] and r["tech"]["buy_action"].startswith("Wait"))
    n_above_200 = sum(1 for r in rows if r["tech"] and r["tech"]["above_200"])

    sector_counts: dict[str, int] = {}
    for r in rows:
        s = r.get("fine_sector") or r.get("sector") or "Unknown"
        sector_counts[s] = sector_counts.get(s, 0) + 1
    sector_table = sorted(sector_counts.items(), key=lambda kv: -kv[1])

    lines: list[str] = []
    lines.append("# Multibagger smid-cap basket - May 2026")
    lines.append("")
    lines.append(f"_Generated: {asof:%Y-%m-%d %H:%M}_  ")
    lines.append("_Universe: 282 NSE stocks in mcap band **Rs.2,000 - 50,000 Cr** (alpha-rich smid-cap zone)._  ")
    lines.append(f"_Top {len(rows)} multibagger candidates ranked by a 7-component framework + anti-froth filter._  ")
    lines.append(f"_Tier breakdown (top {len(rows)}): **TIER 1 HIGH = {len(tier1)}** | **TIER 2 MEDIUM = {len(tier2)}** | **TIER 3 WATCH = {len(tier3)}**_  ")
    lines.append(f"_Tech overlay: **{n_buy_now}** in buy-zone | **{n_wait}** wait-for-pullback | **{n_above_200}/{len(rows)}** above 200d-SMA._")
    lines.append("")
    lines.append("> **Hunting horizon:** 2-3 year hold. Targets multiples (2-5x), not 20% swings. **Entry tactic still matters** - don't chase extended names; let the tech overlay tell you when to nibble.  ")
    lines.append("> **This is research, NOT financial advice.**")
    lines.append("")

    # === SCORING METHOD ===
    lines.append("## Scoring framework")
    lines.append("")
    lines.append("Different DNA from the large-cap basket. Multibagger scorer weights:")
    lines.append("")
    lines.append("| Component | Pts | Rationale |")
    lines.append("|---|---:|---|")
    lines.append("| Growth (Sales/Profit 3y, TTM accel) | **30** | Sustained >20% top-line + non-linear PAT = inflection signal |")
    lines.append("| Quality (ROCE, ROE 5y, pros-cons) | **20** | Reinvestment runway; ROCE>20% over a cycle separates real compounders |")
    lines.append("| Capital efficiency (OPM, op-leverage) | **8** | High margins + sales growth = operating-leverage flywheel |")
    lines.append("| Valuation (PEG, P/B, EV proxy) | **15** | Pay up for growth (PEG), refuse to pay for froth (P/B>12 hard cap) |")
    lines.append("| Promoter (holding band 40-70%) | **10** | Skin-in-game without choking liquidity; -3pts if pledge data missing |")
    lines.append("| Inflection (TTM vs 3y, sales QoQ) | **10** | Accelerating cycle, not late-cycle peak |")
    lines.append("| Inst delta (4-quarter FII+DII change) | **7** | Early institutional discovery, not crowded trade |")
    lines.append("| **Raw total** |  | **100** |")
    lines.append("| Sector adjust (additive cap) | **+/-8** | Tailwind sectors get a nudge, not a multiplier (rubber-duck'd) |")
    lines.append("| Mcap runway bonus (conditional) | **0/+3/+5** | Smaller mcap = more upside, only if hygiene clean |")
    lines.append("| Anti-froth penalty | **-8 / -10 / -15** | PE>80, P/B>12, mcap>35k+no-tailwind = kill-switches |")
    lines.append("")
    lines.append("**Tier classification:** TIER 1 HIGH requires Final >=85 + clean hygiene + Sales3y >=20% + ROCE >=18% + no anti-froth flag. ")
    lines.append("TIER 2 MEDIUM = 75-85 with <=1 flag. TIER 3 WATCH = 65-75 or 75+ with >=2 flags. <65 = REJECT.")
    lines.append("")

    # === ANTI-FROTH CALLOUTS ===
    afroth_in_top = [r for r in rows if r["multibagger"]["anti_froth_flags"]]
    if afroth_in_top:
        lines.append("## Why top names got demoted from TIER 1 (anti-froth in action)")
        lines.append("")
        lines.append("These appeared at the top of the raw score table but were correctly downgraded by the valuation kill-switches. They're in the top-30 because their **growth + quality** components are real, but **price has already discounted multiple years of perfect execution**.")
        lines.append("")
        lines.append("| Ticker | Sector | Raw | Anti-froth | Final | Tier | Why downgraded |")
        lines.append("|---|---|---:|---:|---:|---|---|")
        for r in afroth_in_top:
            mb = r["multibagger"]
            flags = ", ".join(mb["anti_froth_flags"])
            sector = (r.get("fine_sector") or r.get("sector") or "")[:24]
            lines.append(f"| `{r['ticker']}` | {sector} | {mb['raw_score']:.1f} | {mb['anti_froth_penalty']:.0f} | {mb['final_score']:.1f} | {mb['tier']} | {flags} |")
        lines.append("")
        lines.append("> **Lesson:** these are not bad businesses. They are **bad entry points**. Re-test in 6-12 months if the multiple compresses.")
        lines.append("")

    # === SECTOR DISTRIBUTION ===
    lines.append("## Sector distribution (top 30)")
    lines.append("")
    lines.append("| Sector | Count | Tailwind multiplier* |")
    lines.append("|---|---:|---:|")
    sector_mult = {  # mirror the regime card
        "Power Equipment": "+8 STRONG",
        "Capital Goods": "+8 STRONG",
        "Defence": "+8 STRONG",
        "Pharma - Generics (US)": "+6 MOD",
        "Pharma - CDMO/CRO": "+6 MOD",
        "Hospitals / Diagnostics": "+8 STRONG",
        "Renewable Manufacturing (Solar M": "+6 MOD",
        "Infrastructure / EPC": "+5 MOD",
        "Retail - Jewellery": "+3 NEUTRAL+",
        "Hotels / Tourism": "0 NEUTRAL",
        "Consumer Durables / Appliances": "+3 NEUTRAL+",
        "Auto - Passenger 4W": "0 NEUTRAL",
        "Private Banks": "0 NEUTRAL",
        "Logistics - Land/Express": "0 NEUTRAL",
        "Metals - Steel": "-3 NEUTRAL-",
    }
    for s, n in sector_table:
        mult = sector_mult.get(s, "0 NEUTRAL")
        lines.append(f"| {s} | {n} | {mult} |")
    lines.append("")
    lines.append("_*from `data/regime_card_202605.json` - applied additively, capped at +/-8 pts._")
    lines.append("")

    # === MASTER ENTRY TABLE ===
    lines.append("## Master table - all 30 ranked candidates with tech overlay")
    lines.append("")
    lines.append("| # | Ticker | Deep-dive | Tier | Sector | Mcap (Cr) | Score | CMP | Buy zone | Stop | T1 | RR | Tag |")
    lines.append("|---:|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|")
    for i, r in enumerate(rows, 1):
        mb = r["multibagger"]
        t = r.get("tech") or {}
        sector = (r.get("fine_sector") or r.get("sector") or "")[:24]
        link = _md_link("MD", r.get("deepdive_path"))
        if not t:
            lines.append(f"| {i} | `{r['ticker']}` | {link} | {mb['tier']} | {sector} | {r.get('mcap_cr',0):,.0f} | {mb['final_score']:.1f} | - | (no data) | - | - | - | - |")
            continue
        cmp_s = _fmt_money(t["cmp"])
        stop_s = _fmt_money(t["stop"])
        t1_s = _fmt_money(t["target1"])
        tag = f"{t['ma_tag']} / {t['rsi_tag']} / {t['macd_dir']} / {t['trend']}"
        lines.append(
            f"| {i} | `{r['ticker']}` | {link} | {mb['tier']} | {sector} | {r.get('mcap_cr',0):,.0f} | {mb['final_score']:.1f} | "
            f"{cmp_s} | {t['buy_action']} | {stop_s} | {t1_s} | {t['rr']:.1f} | {tag} |"
        )
    lines.append("")
    lines.append("> Legend: `A200/A50/A20` = above 200/50/20 day MAs (full uptrend stack). `RSI OB` = overbought. `MACD+` = momentum positive. `Trending` = all systems go; `Pullback` = healthy correction in uptrend; `LT-up, ST-weak` = wait; `Below 200d` = trend broken, reset needed.")
    lines.append("")

    # === TIER 1 CARDS ===
    if tier1:
        lines.append("## TIER 1 HIGH - core conviction multibaggers")
        lines.append("")
        lines.append("**Position size: 4-7% each (3 names = ~15-20% of portfolio).** These cleared every gate: final score >=85, hygiene clean, Sales3y >=20%, ROCE >=18%, no anti-froth flag. Hold 2-3 years through volatility; review only on thesis-break events listed below.")
        lines.append("")
        for r in tier1:
            _emit_card(lines, r, depth="full")

    # === TIER 2 CARDS ===
    if tier2:
        lines.append("## TIER 2 MEDIUM - high-conviction adds")
        lines.append("")
        lines.append("**Position size: 2-4% each.** Score 75-85 with at most one hygiene flag. Mostly subagent-verified theses; a few have one resolvable concern (e.g., CEMPRO's Adani open-offer absorbing free-float, CGCL's QIP-driven promoter dilution endorsed by FII/DII inflow).")
        lines.append("")
        for r in tier2:
            _emit_card(lines, r, depth="mini")

    # === TIER 3 TABLE ===
    if tier3:
        lines.append("## TIER 3 WATCH - holding-pen names")
        lines.append("")
        lines.append("**Position size: 0% until trigger fires.** Score 65-75 OR 75+ with >=2 hygiene flags. Multibagger optionality exists but needs a fundamental confirmation event before deploying capital. Watch the listed trigger.")
        lines.append("")
        lines.append("| Ticker | Deep-dive | Tier reason | Subagent call | Re-rate trigger |")
        lines.append("|---|---|---|---|---|")
        for r in tier3:
            ticker = r["ticker"]
            thesis = SUBAGENT_THESIS.get(ticker) or PREEXISTING_BLURBS.get(ticker, {})
            call = thesis.get("call", "review MD")
            flags = ", ".join(r["multibagger"]["hygiene_flags"]) or "score 65-75"
            trigger = _trigger_for(ticker, r)
            lines.append(f"| `{ticker}` | {_md_link('MD', r.get('deepdive_path'))} | {flags} | {call} | {trigger} |")
        lines.append("")

    # === BUY-NOW / WAIT SPLIT ===
    buy_now_rows = [r for r in rows if r["tech"] and r["tech"]["buy_action"].startswith("Buy")]
    wait_rows = [r for r in rows if r["tech"] and r["tech"]["buy_action"].startswith("Wait")]
    if buy_now_rows:
        lines.append(f"## Buy-now subset ({len(buy_now_rows)})")
        lines.append("")
        lines.append("Names where price is in the entry zone right now. **Filter further by tier** before placing orders - a TIER 3 'buy now' is still a watch-only signal until the re-rate trigger fires.")
        lines.append("")
        lines.append("| # | Ticker | Deep-dive | Tier | CMP | Buy | Stop | T1 | RR | Risk % | Reward % |")
        lines.append("|---:|---|---|---|---:|---|---:|---:|---:|---:|---:|")
        for i, r in enumerate(buy_now_rows, 1):
            t = r["tech"]
            risk_pct = (t["cmp"] - t["stop"]) / t["cmp"] * 100.0
            rew_pct = (t["target1"] - t["cmp"]) / t["cmp"] * 100.0
            lines.append(
                f"| {i} | `{r['ticker']}` | {_md_link('MD', r.get('deepdive_path'))} | {r['multibagger']['tier']} | "
                f"{_fmt_money(t['cmp'])} | {t['buy_action']} | {_fmt_money(t['stop'])} | "
                f"{_fmt_money(t['target1'])} | {t['rr']:.1f} | {risk_pct:.1f}% | {rew_pct:.1f}% |"
            )
        lines.append("")

    if wait_rows:
        lines.append(f"## Wait-for-pullback subset ({len(wait_rows)})")
        lines.append("")
        lines.append("Names that are extended (>5% above EMA20). Set buy-stop alerts at the listed zone; don't chase.")
        lines.append("")
        lines.append("| # | Ticker | Deep-dive | Tier | CMP | %ext above EMA20 | Wait zone | Stop (if filled) | T1 |")
        lines.append("|---:|---|---|---|---:|---:|---|---:|---:|")
        for i, r in enumerate(wait_rows, 1):
            t = r["tech"]
            ext = (t["cmp"] - t["ema20"]) / t["ema20"] * 100.0
            lines.append(
                f"| {i} | `{r['ticker']}` | {_md_link('MD', r.get('deepdive_path'))} | {r['multibagger']['tier']} | "
                f"{_fmt_money(t['cmp'])} | {ext:+.1f}% | {t['buy_action']} | "
                f"{_fmt_money(t['stop'])} | {_fmt_money(t['target1'])} |"
            )
        lines.append("")

    # === ALLOCATION FRAMEWORK ===
    lines.append("## Position-sizing framework")
    lines.append("")
    lines.append("**Total multibagger allocation: 30-50% of equity portfolio** (the rest stays in large-cap basket, F&O, and cash). Within the multibagger sleeve:")
    lines.append("")
    lines.append(f"| Tier | # names | Sizing each | Total tier sleeve | Capital deployment |")
    lines.append("|---|---:|---|---|---|")
    lines.append(f"| TIER 1 HIGH | {len(tier1)} | 4-7% | ~15-20% | Deploy 1/3 on buy-zone fill, 1/3 on -10% drawdown, 1/3 on Q1 FY27 results print |")
    lines.append(f"| TIER 2 MEDIUM | {len(tier2)} | 2-4% | ~25-35% | Deploy 1/2 on buy-zone fill, 1/2 on results-confirmation print |")
    lines.append(f"| TIER 3 WATCH | {len(tier3)} | 0% (watch) | 0% | Move to TIER 2 only after re-rate trigger fires |")
    lines.append("")
    lines.append("- **Hard stops:** use the technical stop column above. If stop is hit, exit even on TIER 1 - the thesis has changed or entry was wrong.")
    lines.append("- **Sector cap:** no more than **35% in any single sector** (currently most-concentrated: Capital Goods ~5-6 names).")
    lines.append("- **Liquidity check:** for names with mcap <Rs.10,000 Cr, cap per-name at 3% even if tier says higher (e.g., TARIL Rs.9,352 Cr).")
    lines.append("- **Re-balance trigger:** any TIER 1 name that doubles -> trim back to original weight, rotate gains into TIER 2 names that still have runway.")
    lines.append("")

    # === HOLD-WITH-CARE / EDGE CASES ===
    lines.append("## Edge cases the scorer flagged but subagents resolved")
    lines.append("")
    lines.append("- **`stock_1y_negative` is a multibagger FEATURE, not a bug.** A depressed 1y price often *precedes* the inflection. ACE is the case-in-point: -10% on the year is post-rally mean reversion after a 4x runup; fundamentals (Q4 sales +7% YoY at 17% OPM) confirm the engine is intact. Don't auto-skip names with this flag - read the MD.")
    lines.append("- **CEMPRO's 'inst-exit' is a false positive.** The Adani open-offer in Jun-2025 absorbed FII+DII stakes into promoter holding (46.64% -> 67.46%); not a discretionary exit. Numbers pass every stress test.")
    lines.append("- **CGCL's 'promoter -10pp' is a Rs.2,000 Cr QIP** that was over-subscribed by FII+5pp/DII+6pp. Re-tier from TIER 3 to TIER 2 BUILD per subagent.")
    lines.append("- **ENGINERSIN's P/E is 17.6x, NOT 30x** as initial brief suggested. Re-rating asymmetry is BETTER than feared - though still framed as a defensive 2x doubler (35% of PAT is treasury income, can't go full hypergrowth).")
    lines.append("")
    lines.append("## Universal hygiene gaps - verify before deploying capital")
    lines.append("")
    lines.append("The screener.in cached pages don't expose three high-importance datapoints. **Every TIER 1 + TIER 2 name carries the same universal flag.** Before sizing in:")
    lines.append("")
    lines.append("- **Pledged %** - check the latest BSE/NSE filing for any promoter pledge. Reject any name with pledge >15% even if tier says BUY (already done for the visible cases - e.g., NUVAMA PAG-pledge 62.8% is reflected in subagent's risk callout).")
    lines.append("- **CFO/PAT ratio** - need >= 0.75 over last 3y average. RRKABEL flagged at 0.60 in FY26; subagent says it must mean-revert in FY27. Verify on next concall.")
    lines.append("- **Debt/Equity + interest coverage** - need D/E <0.5 and interest cover >4x. Hidden contingent liabilities can blow this up; check AR notes.")
    lines.append("")
    lines.append("These don't change the rankings but **do change position-sizing**. Treat as a personal pre-flight checklist per name.")
    lines.append("")

    # === OPEN CONSIDERATIONS ===
    lines.append("## Open considerations (defer-to-user)")
    lines.append("")
    lines.append("1. **Extend universe to ranks 501-700?** Currently floor is ~Rs.4,713 Cr (already in cache). True microcap range (Rs.2k-4.7k Cr) is *not* covered. Rubber-duck recommended adding, with stricter hygiene gates. Defer unless explicitly requested.")
    lines.append("2. **TIER 1 only has 3 names** - tight by design (per rubber-duck critique). Could relax threshold to final >=80 to get ~7 names total. Defer until user reviews the 3-name TIER 1.")
    lines.append("3. **All 17 newly-deep-dived names ran on Opus 4.7** with multibagger-specific 14-section schema. The 13 pre-existing MDs (HBLENGINE, NATCOPHARM, APARINDS, etc.) use the older 12-section sector/topmcap schema - if you want them re-done in multibagger schema, ~1hr to dispatch another subagent wave.")
    lines.append("")

    lines.append("## Disclaimer")
    lines.append("")
    lines.append("This is research, **not financial advice**. Every fact traces back to `data/screener_pages/<TICKER>.html` (cached at run time) and the per-stock deep-dive MDs in `analyses_topmcap/`. The technical overlay uses `yfinance` daily OHLCV as of the Generated date above - re-run `python -m tools.build_multibagger_basket` after any 2-3% market move before placing an order.")
    lines.append("")
    lines.append(f"**Inputs:** `data/multibagger_ranked.json` (282 stocks scored), `data/regime_card_202605.json`.  ")
    lines.append("**Per-stock evidence:** `analyses_topmcap/MB_*.md` (17 multibagger deep-dives) + 13 pre-existing topmcap MDs (linked from each row above).")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def _trigger_for(ticker: str, r: dict) -> str:
    """Suggest a re-rate trigger for a TIER 3 name."""
    triggers = {
        "BLS": "Clean FY26 AR (RPT + auditor commentary) + Q4 FY26 OPM stabilising >27%",
        "JYOTICNC": "Q4 FY26 WC days compressing from 203 + order intake re-accelerating >15%",
        "TBOTEK": "Q4 FY26 SG&A leverage promise delivers (debtor-days < 600)",
        "EMCURE": "India growth re-accelerating to >12% + Bain Capital exit completes (overhang lifts)",
        "CHALET": "Hotel cycle confirms FY27 RevPAR sustaining; Powai project monetisation clarity",
        "TARIL": "FY27 OCF turns positive (FY26 was -Rs.105 Cr vs Rs.272 Cr NP) - WC trap resolved",
        "CGCL": "ALREADY UPGRADED to TIER 2 BUILD by subagent - see MD",
        "PREMIERENE": "P/B compresses to <7x via earnings catchup or price drawdown",
        "ACUTAAS": "P/B compresses to <8x; client-concentration discloses; FDA inspection clean",
        "ZENTEC": "FY27 order book visibility + execution-rate verification",
        "PGEL": "Customer concentration disclosure + ODM margin expansion confirmed",
        "WELCORP": "Steel cycle confirms not late-peak; US Section 232 tariff outcome benign",
        "INOXWIND": "Execution rate on order book + promoter pledge fully released",
    }
    return triggers.get(ticker, "Re-read deep-dive MD; await next quarterly results print")


def _emit_card(lines: list[str], r: dict, depth: str) -> None:
    ticker = r["ticker"]
    mb = r["multibagger"]
    t = r.get("tech") or {}
    thesis = SUBAGENT_THESIS.get(ticker) or PREEXISTING_BLURBS.get(ticker, {})
    call = thesis.get("call", "Review MD")
    scenarios = thesis.get("scenarios", "see deep-dive")
    risks = thesis.get("risks", "see deep-dive risk section")
    cmp_s = _fmt_money(t.get("cmp")) if t else "-"
    sector = r.get("fine_sector") or r.get("sector") or "Unknown"
    mc = r.get("mcap_cr", 0)
    dd = r.get("deepdive_path")

    lines.append(f"### {ticker} ({sector}) - {mb['tier']}, Final {mb['final_score']:.1f}")
    lines.append("")
    lines.append(f"- **Deep-dive:** {_md_link(dd or '(no MD)', dd)}  ")
    lines.append(f"- **Mcap:** Rs.{mc:,.0f} Cr | **CMP:** {cmp_s}  ")
    if t:
        lines.append(f"- **Tech setup:** {t['ma_tag']} / {t['rsi_tag']} / {t['macd_dir']} / {t['trend']}; **buy zone** {t['buy_action']}, **stop** {_fmt_money(t['stop'])}, **T1** {_fmt_money(t['target1'])} (RR {t['rr']:.1f})  ")
    lines.append(f"- **Subagent call:** {call}  ")
    lines.append(f"- **Scenarios (3y):** {scenarios}  ")
    lines.append(f"- **Key risks:** {risks}  ")
    comp = mb["components"]
    lines.append(
        f"- **Components:** Growth {comp['growth']['pts']:.1f}/30 | "
        f"Quality {comp['quality']['pts']:.1f}/20 | "
        f"CapEff {comp['capital_eff']['pts']:.1f}/8 | "
        f"Val {comp['valuation']['pts']:.1f}/15 | "
        f"Promoter {comp['promoter']['pts']:.1f}/10 | "
        f"Inflection {comp['inflection']['pts']:.1f}/10 | "
        f"Inst-delta {comp['inst_delta']['pts']:.1f}/7"
    )
    flags = mb.get("hygiene_flags") or []
    if flags:
        lines.append(f"- **Hygiene flags to verify:** {', '.join(flags)}")
    lines.append("")
    if depth == "full":
        lines.append("")  # extra spacing for tier 1 cards


if __name__ == "__main__":
    raise SystemExit(main())
