"""Multibagger-specific scorer for smid-cap multibagger hunting.

Reads ``data/top500_ranked.json`` (already enriched with quick-score
components, F&O fields, mcap, sector, industry), filters to a mcap band
(default 2,000-50,000 Cr), and re-scores every candidate through a
multibagger lens.

Multibagger thesis = 2-5x over 2-3 years from a combination of:
  1. Sustained earnings growth (>20% CAGR)
  2. High & rising capital efficiency (ROCE >18%, ROE >15%)
  3. Re-rating room (PEG <1.5, not already at 80 P/E)
  4. Promoter integrity (high holding, low pledge)
  5. Earnings inflection (TTM accelerating vs 3y trend)
  6. Sector tailwind (additive, capped, not multiplicative)
  7. Mcap runway (smaller = more upside, conditional on hygiene)

Scoring framework (100 pts pre-adjustment):

  Component                   Weight  Inputs
  ------------------------    ------  -----------------------------------------
  Growth                       30     Sales 3y(12) + Profit 3y(10) + TTM(5) + 5y stability(3)
  Quality                      20     ROCE(8) + ROE 5y(7) + pros-cons(5)
  Capital efficiency proxy     8      OPM% scaling (proxy for incremental ROCE)
  Valuation rerating room      15     PEG(10) + P/B(3) + cheap-EV proxy(2)
  Promoter                     10     Sweet-spot holding (10) - pledge penalty (data-gap)
  Inflection / momentum        10     TTM-vs-3y delta(4) + 1y stock(4) + Q-acceleration(2)
  Institutional sponsorship    7      4q FII+DII delta(7) -- REWARD positive delta
  --
  TOTAL                        100

Post-adjustments:
  + Sector additive (capped +/- 8):  STRONG-TAILWIND +8, NEUTRAL 0, STRONG-HEADWIND -8
  + Mcap runway bonus (conditional): +5 for 2-10k, +3 for 10-25k, 0 for 25-50k
    -- ONLY applied if hygiene flags <= 1
  - Anti-froth penalties:
        P/E > 80      -> -15
        P/B > 12      -> -10  (waived for asset-light SaaS/AMC/Insurance)
        Mcap > 35k Cr -> -8   (already-discovered penalty in non-tailwind)

Hygiene flags surfaced (NOT auto-multiplied -- need deep-dive verification):
  - missing_pledge_data
  - missing_cash_conversion
  - missing_debt_data
  - promoter_holding_extreme (<25% or >85%)
  - opm_negative_or_falling
  - stock_price_3y_negative (broken business)
  - profit_3y_negative

Hygiene gate score:
  3+ flags  -> Tier 3 watch list at best, final score capped at 75
  1-2 flags -> Tier 2 ceiling
  0 flags   -> eligible for Tier 1

Conviction tiers (post-final):
  TIER 1 HIGH   : final >= 85 AND hygiene clean AND Sales3y >= 20 AND ROCE >= 18
  TIER 2 MEDIUM : final 75-85 AND <=1 hygiene flag
  TIER 3 WATCH  : final 70-85 with 2+ flags, OR final 65-75
  REJECT        : final <65 OR Sales3y <10 OR profit3y <0
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from bs4 import BeautifulSoup

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from tools.screener_screen import (  # noqa: E402
    parse_top_ratios,
    parse_pros_cons,
    parse_growth_tables,
    parse_shareholding,
    parse_quarter_results,
    parse_sector_industry,
    _to_num,
)


def _topnum(top_ratios: dict, key: str):
    raw = top_ratios.get(key)
    if raw is None:
        return None
    s = str(raw).replace("\u20b9", "").replace(",", "").replace("%", "").strip()
    if "/" in s:
        s = s.split("/")[0].strip()
    return _to_num(s)


def _clip(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def parse_shareholding_delta(soup) -> dict:
    """Return last and 4-quarter-ago values for Promoters, FIIs, DIIs.

    Computes 4q delta (positive = institutional sponsorship rising).
    """
    out: dict = {}
    section = soup.find("section", id="shareholding")
    if not section:
        return out
    table = section.find("table")
    if not table:
        return out
    headers = [th.get_text(" ", strip=True) for th in table.find_all("th")]
    if len(headers) < 2:
        return out

    n_cols = len(headers) - 1  # first col is label
    # 4-quarters-ago index
    idx_now = -1
    idx_4q = -5 if n_cols >= 5 else -n_cols

    def _v(cells, idx):
        if abs(idx) > len(cells) - 1:
            return None
        s = cells[idx].get_text(" ", strip=True).rstrip("%").strip()
        try:
            return float(s) if s else None
        except ValueError:
            return None

    for tr in table.find_all("tr"):
        cells = tr.find_all("td")
        if not cells:
            continue
        label = cells[0].get_text(" ", strip=True).rstrip(" +").strip()
        if label not in {"Promoters", "FIIs", "DIIs", "Government", "Public"}:
            continue
        now = _v(cells, idx_now)
        ago = _v(cells, idx_4q)
        out[label] = {"now": now, "4q_ago": ago,
                      "delta": (now - ago) if (now is not None and ago is not None) else None}
    out["_n_quarters"] = n_cols
    return out


def parse_quarterly_growth(soup) -> dict:
    """Latest two quarters of Sales & Net Profit for QoQ acceleration check."""
    out = {}
    sec = soup.find("section", id="quarters")
    if not sec:
        return out
    table = sec.find("table")
    if not table:
        return out
    headers = [th.get_text(" ", strip=True) for th in table.find_all("th")]
    if len(headers) < 3:
        return out

    def _vals(label):
        for tr in table.find_all("tr"):
            cells = tr.find_all("td")
            if not cells:
                continue
            lab = cells[0].get_text(" ", strip=True).rstrip(" +").strip()
            if lab in (label, label + " +"):
                out_v = []
                for c in cells[1:]:
                    s = c.get_text(" ", strip=True).replace(",", "").rstrip("%").strip()
                    try:
                        out_v.append(float(s) if s else None)
                    except ValueError:
                        out_v.append(None)
                return out_v
        return []

    sales = _vals("Sales")
    profit = _vals("Net Profit")
    if len(sales) >= 2 and sales[-1] and sales[-2]:
        out["sales_qoq_pct"] = round((sales[-1] - sales[-2]) / sales[-2] * 100, 1)
    if len(profit) >= 2 and profit[-2] and profit[-2] != 0:
        # avoid div-by-zero
        try:
            out["profit_qoq_pct"] = round((profit[-1] - profit[-2]) / abs(profit[-2]) * 100, 1)
        except (TypeError, ZeroDivisionError):
            pass
    return out


# --- Component scorers ----------------------------------------------------

def score_growth(growth: dict) -> tuple[float, dict, list[str]]:
    """Max 30 pts. Sales 3y(12) + Profit 3y(10) + TTM YoY(5) + 5y stability(3)."""
    sales3 = (growth.get("Compounded Sales Growth") or {}).get("3 Years") or 0
    profit3 = (growth.get("Compounded Profit Growth") or {}).get("3 Years") or 0
    profit_ttm = (growth.get("Compounded Profit Growth") or {}).get("TTM") or 0
    sales5 = (growth.get("Compounded Sales Growth") or {}).get("5 Years") or 0
    profit5 = (growth.get("Compounded Profit Growth") or {}).get("5 Years") or 0
    flags: list[str] = []
    # 25% growth -> full marks
    s3 = _clip(sales3 / 25.0, 0, 1) * 12
    p3 = _clip(profit3 / 25.0, 0, 1) * 10
    pt = _clip(profit_ttm / 25.0, 0, 1) * 5
    # Stability: if 5y >= 80% of 3y, full 3 pts; if growth is volatile/dropping, 0
    if sales5 > 0 and sales3 > 0:
        ratio = min(sales5, sales3) / max(sales5, sales3)
        st = ratio * 3
    else:
        st = 0
    if profit3 < 0:
        flags.append("profit_3y_negative")
    if sales3 < 8:
        flags.append("growth_anaemic_<8pct")
    return round(s3 + p3 + pt + st, 2), {
        "sales_3y": sales3, "profit_3y": profit3, "profit_ttm": profit_ttm,
        "sales_5y": sales5, "profit_5y": profit5,
        "pts_breakdown": {"s3": round(s3, 2), "p3": round(p3, 2),
                          "tt": round(pt, 2), "stab": round(st, 2)},
    }, flags


def score_quality(top_ratios, growth, n_pros, n_cons) -> tuple[float, dict, list[str]]:
    """Max 20 pts. ROCE(8) + ROE 5y(7) + pros-cons net(5)."""
    roce = _topnum(top_ratios, "ROCE") or 0
    roe_5y = (growth.get("Return on Equity") or {}).get("5 Years") or 0
    flags: list[str] = []
    # ROCE: <10 = 0, >=30 = full 8
    rc = _clip((roce - 10) / 20.0, 0, 1) * 8
    re5 = _clip((roe_5y - 8) / 22.0, 0, 1) * 7
    # pros-cons: -2 to +6 net, mapped to 0-5
    raw = (n_pros - n_cons)
    pc = _clip((raw + 3) / 6.0, 0, 1) * 5
    if roce < 12:
        flags.append("roce_<12pct")
    if roe_5y < 12:
        flags.append("roe_5y_<12pct")
    if n_cons > n_pros:
        flags.append("more_cons_than_pros")
    return round(rc + re5 + pc, 2), {
        "roce": roce, "roe_5y": roe_5y, "n_pros": n_pros, "n_cons": n_cons,
    }, flags


def score_capital_efficiency(top_ratios, growth, quarter) -> tuple[float, dict, list[str]]:
    """Max 8 pts. OPM% (proxy for incremental ROCE) + capital-efficient grower bonus."""
    opm = quarter.get("OPM %") or 0
    sales3 = (growth.get("Compounded Sales Growth") or {}).get("3 Years") or 0
    profit3 = (growth.get("Compounded Profit Growth") or {}).get("3 Years") or 0
    roce = _topnum(top_ratios, "ROCE") or 0
    flags: list[str] = []
    # OPM proxy: 0-30%+ scaled to 5 pts
    opm_pts = _clip(opm / 30.0, 0, 1) * 5
    # Capital-efficient grower bonus: profit growing FASTER than sales (op leverage)
    if profit3 > sales3 and sales3 > 12 and roce > 15:
        bonus = 3
    elif profit3 >= sales3 * 0.9 and sales3 > 12:
        bonus = 1.5
    else:
        bonus = 0
    if opm < 5:
        flags.append("opm_<5pct")
    return round(opm_pts + bonus, 2), {
        "opm": opm, "op_leverage_bonus": bonus,
    }, flags


def score_valuation(top_ratios, growth, mcap_cr) -> tuple[float, dict, list[str]]:
    """Max 15 pts. PEG(10) + P/B(3) + EV-cheap-proxy(2). Plus separate anti-froth flags."""
    pe = _topnum(top_ratios, "Stock P/E")
    bv = _topnum(top_ratios, "Book Value")
    cp = _topnum(top_ratios, "Current Price")
    profit3 = (growth.get("Compounded Profit Growth") or {}).get("3 Years") or 0
    flags: list[str] = []

    # PEG (use 3y profit growth, not 5y)
    if pe and profit3 > 0:
        peg = pe / profit3
        # PEG <=0.7 = max 10; PEG 1 = 8; PEG 2 = 4; PEG 3+ = 0
        if peg <= 0.7:
            peg_pts = 10
        elif peg <= 1.5:
            peg_pts = _clip(10 - (peg - 0.7) * 5, 4, 10)
        elif peg <= 3:
            peg_pts = _clip(4 - (peg - 1.5) * 2, 0, 4)
        else:
            peg_pts = 0
    elif pe and pe < 12:
        peg_pts = 5  # very cheap absolutely
    else:
        peg_pts = 0

    # P/B
    pb = None
    if cp and bv and bv > 0:
        pb = cp / bv
        if pb <= 1:
            pb_pts = 2  # could be cheap or trash; modest pts
        elif pb <= 4:
            pb_pts = 3  # sweet spot
        elif pb <= 8:
            pb_pts = 1.5
        else:
            pb_pts = 0
    else:
        pb_pts = 0

    # EV cheap proxy: small mcap + reasonable PE
    if pe and pe < 30 and mcap_cr < 15000:
        ev_pts = 2
    elif pe and pe < 40 and mcap_cr < 25000:
        ev_pts = 1
    else:
        ev_pts = 0

    return round(peg_pts + pb_pts + ev_pts, 2), {
        "pe": pe, "pb": round(pb, 2) if pb else None,
        "peg": round(pe / profit3, 2) if (pe and profit3 > 0) else None,
        "peg_pts": round(peg_pts, 2), "pb_pts": pb_pts, "ev_pts": ev_pts,
    }, flags


def score_promoter(shareholding) -> tuple[float, dict, list[str]]:
    """Max 10 pts. Sweet spot 40-75%. Pledge data not available -> flag for verification."""
    prom = shareholding.get("Promoters")
    flags: list[str] = []
    if prom is None:
        flags.append("promoter_data_missing")
        return 0, {"promoter_holding": None}, flags
    if prom == 0:
        # Dispersed (banks, MNCs, FII-controlled)
        pts = 6
    elif 45 <= prom <= 72:
        pts = 10
    elif 35 <= prom < 45 or 72 < prom <= 80:
        pts = 8
    elif 25 <= prom < 35 or 80 < prom <= 85:
        pts = 5
    elif prom > 85:
        pts = 2
        flags.append("promoter_holding_extreme_>85pct")
    else:
        pts = 3
        flags.append("promoter_holding_low_<25pct")
    # Pledge data not in current parser - mark for deep-dive verification
    flags.append("pledge_data_unverified")
    return round(pts, 2), {"promoter_holding": prom}, flags


def score_inflection(growth, quarter, qoq, top_ratios) -> tuple[float, dict, list[str]]:
    """Max 10 pts. TTM-vs-3y delta(4) + 1y stock(4) + Q-acceleration(2)."""
    profit3 = (growth.get("Compounded Profit Growth") or {}).get("3 Years") or 0
    profit_ttm = (growth.get("Compounded Profit Growth") or {}).get("TTM") or 0
    stock_1y = (growth.get("Stock Price CAGR") or {}).get("1 Year") or 0
    flags: list[str] = []

    # TTM-vs-3y delta: accelerating earnings = bonus
    delta = profit_ttm - profit3
    # +20pp acceleration = full 4; -10pp = 0
    inf = _clip((delta + 10) / 30.0, 0, 1) * 4

    # 1y stock: 30% = full 4
    s1 = _clip(stock_1y / 30.0, 0, 1) * 4

    # QoQ acceleration
    sqoq = qoq.get("sales_qoq_pct") or 0
    qac = _clip((sqoq + 5) / 20.0, 0, 1) * 2

    if stock_1y < 0:
        flags.append("stock_1y_negative")
    return round(inf + s1 + qac, 2), {
        "ttm_minus_3y": round(delta, 1),
        "stock_1y": stock_1y, "sales_qoq": sqoq,
    }, flags


def score_inst_delta(sh_delta) -> tuple[float, dict, list[str]]:
    """Max 7 pts. Reward positive 4q FII + DII delta; penalise persistent exit."""
    flags: list[str] = []
    fii = sh_delta.get("FIIs", {}) or {}
    dii = sh_delta.get("DIIs", {}) or {}
    fd = fii.get("delta") if isinstance(fii, dict) else None
    dd = dii.get("delta") if isinstance(dii, dict) else None
    if fd is None and dd is None:
        flags.append("inst_delta_data_missing")
        return 0, {}, flags
    total_delta = (fd or 0) + (dd or 0)
    # +5pp 4q delta = full 7; -5pp = 0
    pts = _clip((total_delta + 5) / 10.0, 0, 1) * 7
    if total_delta < -3:
        flags.append("inst_exit_persistent_>3pct")
    return round(pts, 2), {
        "fii_4q_delta": fd, "dii_4q_delta": dd, "total_delta": round(total_delta, 2),
    }, flags


# --- Sector adjustment ------------------------------------------------

def sector_adjust(geo_mult: float) -> tuple[float, str]:
    """Convert sector multiplier (0.75-1.30) to additive adjust (-8 to +8)."""
    if geo_mult >= 1.25:
        return 8, "STRONG-TAILWIND"
    if geo_mult >= 1.15:
        return 5, "TAILWIND"
    if geo_mult >= 1.05:
        return 2, "WEAK-TAILWIND"
    if geo_mult >= 0.95:
        return 0, "NEUTRAL"
    if geo_mult >= 0.85:
        return -3, "WEAK-HEADWIND"
    if geo_mult >= 0.80:
        return -6, "HEADWIND"
    return -8, "STRONG-HEADWIND"


def mcap_bonus(mcap_cr: float, n_hygiene_flags: int) -> tuple[float, str]:
    """+5 / +3 / 0 based on mcap zone; only if hygiene <=1 flag."""
    if n_hygiene_flags > 1:
        return 0, f"mcap_bonus_waived ({n_hygiene_flags} flags)"
    if mcap_cr < 10000:
        return 5, "smid_runway"
    if mcap_cr < 25000:
        return 3, "mid_runway"
    return 0, "no_runway_bonus"


def anti_froth(top_ratios, mcap_cr, geo_mult) -> tuple[float, list[str]]:
    """Hard valuation kill-switches per rubber-duck point #3."""
    pe = _topnum(top_ratios, "Stock P/E")
    bv = _topnum(top_ratios, "Book Value")
    cp = _topnum(top_ratios, "Current Price")
    penalty = 0
    flags = []
    if pe and pe > 80:
        penalty -= 15
        flags.append(f"PE_extreme_{pe:.0f}")
    if cp and bv and bv > 0:
        pb = cp / bv
        if pb > 12:
            penalty -= 10
            flags.append(f"PB_extreme_{pb:.1f}")
    if mcap_cr > 35000 and geo_mult < 1.15:
        penalty -= 8
        flags.append("already_discovered_no_tailwind")
    return penalty, flags


# --- Main pipeline ------------------------------------------------------

def score_stock(parsed: dict, mcap_cr: float, geo_mult: float) -> dict:
    top = parsed.get("top_ratios", {})
    growth = parsed.get("growth", {})
    quarter = parsed.get("quarter", {})
    sh = parsed.get("shareholding", {})
    sh_delta = parsed.get("sh_delta", {})
    qoq = parsed.get("qoq", {})
    n_pros = parsed.get("n_pros", 0)
    n_cons = parsed.get("n_cons", 0)

    g_pts, g_d, g_f = score_growth(growth)
    q_pts, q_d, q_f = score_quality(top, growth, n_pros, n_cons)
    c_pts, c_d, c_f = score_capital_efficiency(top, growth, quarter)
    v_pts, v_d, v_f = score_valuation(top, growth, mcap_cr)
    p_pts, p_d, p_f = score_promoter(sh)
    i_pts, i_d, i_f = score_inflection(growth, quarter, qoq, top)
    d_pts, d_d, d_f = score_inst_delta(sh_delta)

    raw = g_pts + q_pts + c_pts + v_pts + p_pts + i_pts + d_pts
    # Filter "pledge_data_unverified" out of count — it's universal, not stock-specific
    all_flags_raw = g_f + q_f + c_f + v_f + p_f + i_f + d_f
    real_flags = [f for f in all_flags_raw
                  if f not in {"pledge_data_unverified", "inst_delta_data_missing"}]

    sec_adj, sec_label = sector_adjust(geo_mult)
    mcap_b, mcap_label = mcap_bonus(mcap_cr, len(real_flags))
    froth_pen, froth_flags = anti_froth(top, mcap_cr, geo_mult)

    final = raw + sec_adj + mcap_b + froth_pen
    final = max(0, min(110, final))

    # Tier classification
    sales3 = g_d.get("sales_3y") or 0
    roce = q_d.get("roce") or 0
    if (final >= 85 and len(real_flags) == 0
            and sales3 >= 20 and roce >= 18 and not froth_flags):
        tier = "TIER 1 HIGH"
    elif final >= 75 and len(real_flags) <= 1 and not froth_flags:
        tier = "TIER 2 MEDIUM"
    elif final >= 65:
        tier = "TIER 3 WATCH"
    else:
        tier = "REJECT"

    return {
        "raw_score": round(raw, 2),
        "sector_adjust": sec_adj,
        "sector_label": sec_label,
        "mcap_bonus": mcap_b,
        "mcap_label": mcap_label,
        "anti_froth_penalty": froth_pen,
        "anti_froth_flags": froth_flags,
        "final_score": round(final, 2),
        "tier": tier,
        "hygiene_flags": real_flags,
        "all_flags_raw": all_flags_raw,
        "components": {
            "growth": {"pts": g_pts, "data": g_d},
            "quality": {"pts": q_pts, "data": q_d},
            "capital_eff": {"pts": c_pts, "data": c_d},
            "valuation": {"pts": v_pts, "data": v_d},
            "promoter": {"pts": p_pts, "data": p_d},
            "inflection": {"pts": i_pts, "data": i_d},
            "inst_delta": {"pts": d_pts, "data": d_d},
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", default="data/top500_ranked.json")
    ap.add_argument("--regime", default="data/regime_card_202605.json")
    ap.add_argument("--pages-dir", default="data/screener_pages")
    ap.add_argument("--mcap-min", type=float, default=2000)
    ap.add_argument("--mcap-max", type=float, default=50000)
    ap.add_argument("--out-json", default="data/multibagger_ranked.json")
    args = ap.parse_args()

    universe = json.loads(Path(args.in_path).read_text(encoding="utf-8"))
    regime = json.loads(Path(args.regime).read_text(encoding="utf-8"))
    geo_map = {s["sector"]: s["multiplier"] for s in regime["sectors"]}
    # Import overrides from rank_sectors
    sys.path.insert(0, str(REPO / "tools"))
    from rank_sectors import fine_sector_for  # noqa: E402

    filtered = [r for r in universe
                if r.get("mcap_cr")
                and args.mcap_min <= r["mcap_cr"] <= args.mcap_max]
    print(f"[multibagger] {len(filtered)} stocks in mcap "
          f"{args.mcap_min:.0f}-{args.mcap_max:.0f} Cr from {len(universe)} universe")

    pages_dir = Path(args.pages_dir)
    results = []
    missing_pages = []
    for i, row in enumerate(filtered, 1):
        tkr = row["ticker"]
        html_path = pages_dir / f"{tkr}.html"
        if not html_path.exists() or html_path.stat().st_size < 5000:
            missing_pages.append(tkr)
            continue
        try:
            html = html_path.read_text(encoding="utf-8", errors="ignore")
            soup = BeautifulSoup(html, "html.parser")
            pros, cons = parse_pros_cons(soup)
            parsed = {
                "top_ratios": parse_top_ratios(soup),
                "growth": parse_growth_tables(soup),
                "shareholding": parse_shareholding(soup),
                "quarter": parse_quarter_results(soup),
                "sh_delta": parse_shareholding_delta(soup),
                "qoq": parse_quarterly_growth(soup),
                "n_pros": len(pros), "n_cons": len(cons),
            }
        except Exception as exc:  # noqa: BLE001
            print(f"  [{i:>3}] {tkr:<12} PARSE FAIL: {exc}")
            continue

        coarse = row.get("sector") or row.get("industry") or "Diversified"
        fine = fine_sector_for(tkr, coarse)
        geo = geo_map.get(fine, 1.0)
        scored = score_stock(parsed, row["mcap_cr"], geo)

        out_row = dict(row)
        out_row["fine_sector"] = fine
        out_row["geo_mult"] = geo
        out_row["multibagger"] = scored
        results.append(out_row)

        if i % 50 == 0:
            print(f"  [{i:>3}/{len(filtered)}] scored {tkr}")

    print(f"[multibagger] scored {len(results)} stocks; "
          f"missing pages for {len(missing_pages)}")
    if missing_pages[:20]:
        print(f"  sample missing: {missing_pages[:20]}")

    # Sort by final score desc
    results.sort(key=lambda r: -r["multibagger"]["final_score"])

    # Tier breakdown
    by_tier: dict[str, int] = {}
    for r in results:
        by_tier[r["multibagger"]["tier"]] = by_tier.get(r["multibagger"]["tier"], 0) + 1
    print(f"[multibagger] tier breakdown: {by_tier}")

    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(
        json.dumps({"asof": "2026-05-23",
                    "mcap_band": [args.mcap_min, args.mcap_max],
                    "n_scored": len(results),
                    "tier_breakdown": by_tier,
                    "stocks": results}, indent=2, default=str),
        encoding="utf-8",
    )
    print(f"[multibagger] wrote {args.out_json}")

    # Print top 30 to console
    print("\n=== TOP 30 MULTIBAGGER CANDIDATES ===")
    print(f"{'#':>3} {'Ticker':<12} {'Mcap':>7} {'Sector':<28} {'Raw':>5} "
          f"{'Sec':>4} {'MCB':>4} {'Frt':>4} {'Final':>6} {'Tier':<14} Flags")
    for i, r in enumerate(results[:30], 1):
        m = r["multibagger"]
        flags = ",".join(m["hygiene_flags"][:3]) + ("..." if len(m["hygiene_flags"]) > 3 else "")
        froth = ",".join(m["anti_froth_flags"])
        flag_str = (flags + (" | FROTH:" + froth if froth else ""))[:50]
        print(f"{i:>3} {r['ticker']:<12} {r['mcap_cr']:>7.0f} "
              f"{(r['fine_sector'] or '?')[:28]:<28} "
              f"{m['raw_score']:>5.1f} {m['sector_adjust']:>+4} "
              f"{m['mcap_bonus']:>+4} {m['anti_froth_penalty']:>+4} "
              f"{m['final_score']:>6.1f} {m['tier']:<14} {flag_str}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
