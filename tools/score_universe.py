"""
Step B - composite scoring of every stock in the universe.

Scoring framework (100 pts, F&O-aware):
  Growth              22  Sales 5y CAGR + Profit 5y CAGR + TTM profit YoY
  Quality             18  ROCE + ROE 5y avg + pros-cons net count
  Valuation           13  P/E vs growth (PEG-ish) + P/B + Dividend Yield
  Balance sheet       10  Proxy: dividend payout sustainability + OPM
  Institutional flow   9  FII + DII level vs 30% baseline
  Promoter             9  Holding % (40-75% sweet spot, 0=ownership-less is OK for banks)
  Momentum             9  1y + 3y stock CAGR (consistency-weighted)
  F&O tradeability    10  Eligible (+5) + lot size known (+2) + contract value sane (+3)

Source: cached screener.in pages from data/screener_pages/<TICKER>.html
        + F&O fields already injected by Step A.5

Output: data/<universe_basename>_ranked.json - same rows, sorted desc by score,
        with score_components dict and score_total fields added.

Usage:
    python -m tools.score_universe \\
        --in data/nifty50_universe.json \\
        --out data/nifty50_ranked.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

# Reuse parsers from existing super-investor pipeline tool
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.screener_screen import (
    parse_top_ratios,
    parse_pros_cons,
    parse_growth_tables,
    parse_shareholding,
    parse_quarter_results,
    parse_sector_industry,
    _to_num,
)


def _topnum(top_ratios: dict, key: str):
    """Pull a numeric value from the parse_top_ratios dict (handles ₹/% prefix)."""
    raw = top_ratios.get(key)
    if raw is None:
        return None
    s = str(raw).replace("\u20b9", "").replace(",", "").replace("%", "").strip()
    # Handle High / Low style "X / Y"
    if "/" in s:
        s = s.split("/")[0].strip()
    return _to_num(s)


def _clip(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


# -------- component scorers (each returns a value in [0, max_pts]) -----------

def score_growth(growth: dict) -> tuple[float, dict]:
    """Max 22 pts. Sales 5y (8) + Profit 5y (8) + TTM profit (6)."""
    sales5 = (growth.get("Compounded Sales Growth") or {}).get("5 Years") or 0
    profit5 = (growth.get("Compounded Profit Growth") or {}).get("5 Years") or 0
    profit_ttm = (growth.get("Compounded Profit Growth") or {}).get("TTM") or 0

    # Cap each input at 30% growth -> full marks (0% -> 0 pts, linear)
    s = _clip(sales5 / 30.0, 0, 1) * 8
    p = _clip(profit5 / 30.0, 0, 1) * 8
    t = _clip(profit_ttm / 25.0, 0, 1) * 6
    return round(s + p + t, 2), {
        "sales_5y": round(s, 2),
        "profit_5y": round(p, 2),
        "profit_ttm": round(t, 2),
    }


def score_quality(top_ratios: dict, growth: dict, n_pros: int, n_cons: int) -> tuple[float, dict]:
    """Max 18 pts. ROCE (6) + ROE 5y avg (6) + pros-cons net (6)."""
    roce = _topnum(top_ratios, "ROCE") or 0
    roe_5y = (growth.get("Return on Equity") or {}).get("5 Years") or 0

    # ROCE: 10% -> 0 pts, 30% -> full 6 pts (linear)
    rce = _clip((roce - 10) / 20.0, 0, 1) * 6
    re5 = _clip((roe_5y - 8) / 22.0, 0, 1) * 6
    # pros - cons: each net pro = +1 pt, capped at +6 / -6
    pc = _clip((n_pros - n_cons) + 2, 0, 6)  # baseline +2 so neutral -> mid

    return round(rce + re5 + pc, 2), {
        "roce": round(rce, 2),
        "roe_5y": round(re5, 2),
        "pros_cons_net": round(pc, 2),
    }


def score_valuation(top_ratios: dict, growth: dict) -> tuple[float, dict]:
    """Max 13 pts. PEG (6) + P/B (3) + Dividend Yield (4)."""
    pe = _topnum(top_ratios, "Stock P/E")
    bv = _topnum(top_ratios, "Book Value")
    cp = _topnum(top_ratios, "Current Price")
    dy = _topnum(top_ratios, "Dividend Yield") or 0
    profit5 = (growth.get("Compounded Profit Growth") or {}).get("5 Years") or 0

    # PEG: lower is better. PEG <= 1 -> full 6, PEG >= 3 -> 0
    if pe and profit5 > 0:
        peg = pe / profit5
        peg_pts = _clip((3 - peg) / 2.0, 0, 1) * 6
    elif pe and pe < 15:
        peg_pts = 4  # cheap stock with no growth gets some points
    else:
        peg_pts = 0
    peg_pts = round(peg_pts, 2)

    # P/B: 0.5-3 = sweet spot (3 pts), 3-6 = 1.5 pts, > 6 = 0 (banks/financials are exception)
    if cp and bv and bv > 0:
        pb = cp / bv
        if pb < 0.7:
            pb_pts = 1.5  # very cheap can mean trouble
        elif pb <= 3:
            pb_pts = 3
        elif pb <= 6:
            pb_pts = 1.5
        else:
            pb_pts = 0.5
    else:
        pb_pts = 0

    # Dividend Yield: 0% = 0, 4%+ = 4 pts (linear)
    dy_pts = _clip(dy / 4.0, 0, 1) * 4

    return round(peg_pts + pb_pts + dy_pts, 2), {
        "peg": peg_pts,
        "pb": round(pb_pts, 2),
        "dividend_yield": round(dy_pts, 2),
    }


def score_balance_sheet(top_ratios: dict, quarter: dict) -> tuple[float, dict]:
    """
    Max 10 pts. Proxy until we have a balance-sheet parser:
      Dividend Yield > 0.5% AND ROCE > 12 -> profitable & paying = +5
      OPM > 15 -> +5 (operating leverage)
    """
    dy = _topnum(top_ratios, "Dividend Yield") or 0
    roce = _topnum(top_ratios, "ROCE") or 0
    opm = quarter.get("OPM %") or 0

    cash_flow_pts = 5 if (dy > 0.5 and roce > 12) else (3 if roce > 12 else 1 if roce > 8 else 0)
    opm_pts = _clip(opm / 25.0, 0, 1) * 5

    return round(cash_flow_pts + opm_pts, 2), {
        "cash_flow_proxy": round(cash_flow_pts, 2),
        "opm": round(opm_pts, 2),
    }


def score_institutional(shareholding: dict) -> tuple[float, dict]:
    """
    Max 9 pts. FII + DII level relative to 30% baseline (+ headroom for big inst stakes).
    """
    fii = shareholding.get("FIIs") or 0
    dii = shareholding.get("DIIs") or 0
    inst = fii + dii

    # 0% -> 0 pts, 30% -> 5 pts, 60%+ -> 9 pts (linear in two segments)
    if inst < 30:
        pts = (inst / 30.0) * 5
    else:
        pts = 5 + min(inst - 30, 30) / 30.0 * 4

    return round(pts, 2), {
        "fii_dii_total": round(inst, 2),
        "score": round(pts, 2),
    }


def score_promoter(shareholding: dict) -> tuple[float, dict]:
    """
    Max 9 pts. Promoter sweet spot 40-75% = full marks.
    Banks/insurance/PSU often have 0% promoter (govt/dispersed) - give 6 pts to avoid penalty.
    """
    prom = shareholding.get("Promoters")
    if prom is None:
        return 0, {"promoter_holding": None, "rationale": "missing"}

    if prom == 0:
        # Zero promoter -> dispersed/professional ownership (banks, MNCs, FII-controlled)
        pts = 6
    elif 40 <= prom <= 75:
        pts = 9
    elif 30 <= prom < 40 or 75 < prom <= 85:
        pts = 7
    elif prom < 30:
        pts = 4
    else:  # > 85% = no float / pledged-likely
        pts = 5
    return round(pts, 2), {
        "promoter_holding": round(prom, 2),
        "score": round(pts, 2),
    }


def score_momentum(growth: dict) -> tuple[float, dict]:
    """Max 9 pts. 1y CAGR (5) + 3y CAGR (4)."""
    cagr_1y = (growth.get("Stock Price CAGR") or {}).get("1 Year") or 0
    cagr_3y = (growth.get("Stock Price CAGR") or {}).get("3 Years") or 0

    # -30% -> 0, 0% -> 2.5, +30%+ -> 5
    one = _clip((cagr_1y + 30) / 60.0, 0, 1) * 5
    three = _clip((cagr_3y + 20) / 50.0, 0, 1) * 4

    return round(one + three, 2), {
        "cagr_1y": round(one, 2),
        "cagr_3y": round(three, 2),
    }


def score_fno(stock: dict) -> tuple[float, dict]:
    """
    Max 10 pts. F&O eligible (+5), lot size present (+2), contract value sane (+3).

    Live OI / basis / IV will be added later; for now we credit the eligibility
    + tradeability (lot known + reasonable contract value < ₹15L is "tradeable
    by retail").
    """
    fno = stock.get("fno_eligible", False)
    if not fno:
        return 0, {"eligible": False, "lot": 0, "contract": 0}

    eligible_pts = 5
    lot_pts = 2 if stock.get("lot_size_current") else 0

    cv = stock.get("contract_value_inr") or 0
    if cv == 0:
        contract_pts = 0
    elif cv < 1_500_000:  # under ₹15L = retail tradeable
        contract_pts = 3
    elif cv < 3_000_000:  # ₹15-30L = HNI
        contract_pts = 2
    else:
        contract_pts = 1
    return eligible_pts + lot_pts + contract_pts, {
        "eligible": eligible_pts,
        "lot": lot_pts,
        "contract": contract_pts,
    }


# -------- main scorer --------------------------------------------------------

def score_stock(stock: dict) -> dict:
    """Return the stock dict augmented with score_total + score_components."""
    html_path = stock.get("cached_page_path")
    if not html_path or not Path(html_path).exists():
        stock["score_total"] = 0
        stock["score_components"] = {"error": "no cached page"}
        return stock

    soup = BeautifulSoup(Path(html_path).read_text(encoding="utf-8", errors="ignore"), "html.parser")
    top_ratios = parse_top_ratios(soup)
    growth = parse_growth_tables(soup)
    pros, cons = parse_pros_cons(soup)
    shareholding = parse_shareholding(soup)
    quarter = parse_quarter_results(soup)
    classification = parse_sector_industry(soup)

    g_pts, g_det = score_growth(growth)
    q_pts, q_det = score_quality(top_ratios, growth, len(pros), len(cons))
    v_pts, v_det = score_valuation(top_ratios, growth)
    b_pts, b_det = score_balance_sheet(top_ratios, quarter)
    i_pts, i_det = score_institutional(shareholding)
    p_pts, p_det = score_promoter(shareholding)
    m_pts, m_det = score_momentum(growth)
    f_pts, f_det = score_fno(stock)

    total = round(g_pts + q_pts + v_pts + b_pts + i_pts + p_pts + m_pts + f_pts, 2)

    stock["score_total"] = total
    stock["score_components"] = {
        "growth": {"pts": g_pts, "max": 22, **g_det},
        "quality": {"pts": q_pts, "max": 18, **q_det},
        "valuation": {"pts": v_pts, "max": 13, **v_det},
        "balance_sheet": {"pts": b_pts, "max": 10, **b_det},
        "institutional": {"pts": i_pts, "max": 9, **i_det},
        "promoter": {"pts": p_pts, "max": 9, **p_det},
        "momentum": {"pts": m_pts, "max": 9, **m_det},
        "fno": {"pts": f_pts, "max": 10, **f_det},
    }
    # Convenience denormalised fields for downstream filters/reports.
    stock["screener_classification"] = classification
    stock["pros"] = pros
    stock["cons"] = cons
    stock["shareholding"] = shareholding
    stock["latest_quarter"] = quarter
    stock["top_ratios_raw"] = top_ratios
    return stock


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", required=True)
    ap.add_argument("--out", dest="out_path", required=True)
    args = ap.parse_args()

    universe = json.loads(Path(args.in_path).read_text(encoding="utf-8"))
    print(f"[B] scoring {len(universe)} stocks ...")

    for i, stock in enumerate(universe, 1):
        score_stock(stock)
        print(f"  {i:>3}/{len(universe)}  {stock['ticker']:12s}  "
              f"total={stock['score_total']:>5.1f}/100")

    universe.sort(key=lambda s: s.get("score_total", 0), reverse=True)
    Path(args.out_path).write_text(json.dumps(universe, indent=2), encoding="utf-8")

    print(f"\n[B] DONE: scored {len(universe)} stocks")
    print(f"     wrote {args.out_path}")
    print(f"\n     Top 10 by composite score:")
    for r, s in enumerate(universe[:10], 1):
        comp = s["score_components"]
        breakdown = " ".join(
            f"{k[:3]}{comp[k]['pts']:>4.1f}"
            for k in ["growth", "quality", "valuation", "balance_sheet",
                      "institutional", "promoter", "momentum", "fno"]
        )
        print(f"  {r:>2}. {s['ticker']:12s} {s['score_total']:>5.1f}  {breakdown}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
