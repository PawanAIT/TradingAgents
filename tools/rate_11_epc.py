"""
Rate the 11 power/EPC names from the user's screenshot using cached
screener data + May-2026 regime card. Outputs a markdown summary +
JSON for the session record.

Run: python tools/rate_11_epc.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSED = json.loads((ROOT / "data" / "rate11_parsed.json").read_text(encoding="utf-8"))

# Sector mapping (manual based on actual product mix)
SECTOR_MAP = {
    "YASHHIGHV":  ("Power Equipment", 1.25, "STRONG-TAILWIND"),
    "KNRCON":     ("Infrastructure / EPC", 1.15, "TAILWIND"),
    "LIKHITHA":   ("Oil & Gas - CGD pipelines", 1.05, "NEUTRAL+"),  # EPC tilt
    "GARUDA":     ("Infrastructure / EPC", 1.15, "TAILWIND"),
    "WAAREEINDO": ("Renewable Mfg (Solar)", 1.25, "STRONG-TAILWIND"),
    "TECHNOE":    ("Power - Transmission EPC", 1.25, "STRONG-TAILWIND"),
    "SALASAR":    ("Power/Telecom Towers", 1.20, "TAILWIND+"),
    "SHILCHAR":   ("Power Equipment (Transformers)", 1.25, "STRONG-TAILWIND"),
    "SKIPPER":    ("Power Equipment + PVC", 1.25, "STRONG-TAILWIND"),
    "BAJEL":      ("Power - Transmission EPC", 1.25, "STRONG-TAILWIND"),
    "POWERMECH":  ("Power Generation EPC + O&M", 1.18, "TAILWIND"),
}

NAME = {
    "YASHHIGHV": "Yash Highvoltage", "KNRCON": "KNR Constructions",
    "LIKHITHA": "Likhitha Infrastructure", "GARUDA": "Garuda Construction & Engg",
    "WAAREEINDO": "Indosolar (Waaree subsidiary)", "TECHNOE": "Techno Electric & Engg",
    "SALASAR": "Salasar Techno Engg", "SHILCHAR": "Shilchar Technologies",
    "SKIPPER": "Skipper", "BAJEL": "Bajel Projects",
    "POWERMECH": "Power Mech Projects",
}


def num(s):
    if s is None: return None
    s = str(s).replace(",", "").replace("\u20b9", "").replace("%", "")
    s = s.replace("Cr.", "").strip()
    if s in ("", "-", "NaN", "None"): return None
    try: return float(s)
    except ValueError: return None


def score_quality(tr, growth, q):
    """30 pts max."""
    roce = num(tr.get("ROCE"))
    roe  = num(tr.get("ROE"))
    opm  = num(q.get("OPM %"))
    s = 0.0
    if roce is None and roe is None:
        s += 8  # IPO / no history → neutral
    else:
        if roce:
            if roce >= 30: s += 12
            elif roce >= 20: s += 9
            elif roce >= 14: s += 6
            elif roce >= 8: s += 3
        if roe:
            if roe >= 25: s += 10
            elif roe >= 18: s += 7
            elif roe >= 12: s += 4
            elif roe >= 6: s += 2
        if opm:
            if opm >= 25: s += 5
            elif opm >= 15: s += 3
            elif opm >= 10: s += 2
    # cap (ROCE>100 = merger artefact)
    if roce and roce > 60: s -= 4
    return min(max(s, 0), 30)


def score_growth(growth, q):
    """25 pts max."""
    sg = growth.get("Compounded Sales Growth", {})
    pg = growth.get("Compounded Profit Growth", {})
    s5 = sg.get("5 Years"); s3 = sg.get("3 Years"); st = sg.get("TTM")
    p5 = pg.get("5 Years"); p3 = pg.get("3 Years"); pt = pg.get("TTM")
    s = 0.0
    # Use the best available period (5y > 3y > TTM as proxy)
    def band(v, hi=30, mi=20, lo=10):
        if v is None: return 0
        if v >= hi: return 6
        if v >= mi: return 4
        if v >= lo: return 2
        if v >= 0:  return 1
        return -2  # contraction penalty
    s += band(s5 or s3 or st, 25, 15, 8)   # sales 5y/3y proxy
    s += band(p5 or p3 or pt, 30, 18, 10)  # profit 5y/3y proxy
    s += band(st, 25, 12, 5)              # current TTM sales
    s += band(pt, 30, 15, 5)              # current TTM profit
    # bonus for strong 5y profit history
    if p5 and p5 >= 40: s += 4
    elif p5 and p5 >= 25: s += 2
    # penalty for sharp TTM contraction
    if pt and pt <= -25: s -= 3
    return min(max(s, 0), 25)


def score_valuation(tr, growth):
    """20 pts max."""
    pe = num(tr.get("Stock P/E"))
    pb = None
    bv = num(tr.get("Book Value")); cmp_ = num(tr.get("Current Price"))
    if bv and cmp_ and bv > 0:
        pb = cmp_ / bv
    pg = growth.get("Compounded Profit Growth", {})
    g = pg.get("5 Years") or pg.get("3 Years") or pg.get("TTM") or 0
    s = 0.0
    # P/E
    if pe is None or pe < 0:
        s += 4
    elif pe < 10: s += 10
    elif pe < 18: s += 8
    elif pe < 30: s += 6
    elif pe < 45: s += 3
    elif pe < 70: s += 1
    else: s += 0  # >70 frothy or earnings depressed
    # PEG check
    if pe and g and g > 0:
        peg = pe / g
        if peg < 0.6: s += 3
        elif peg < 1.0: s += 2
        elif peg > 2.0: s -= 2
    # P/B sanity
    if pb is not None:
        if pb < 1.5: s += 4
        elif pb < 3.5: s += 3
        elif pb < 6: s += 1
        elif pb >= 9: s -= 3
    return min(max(s, 0), 20)


def score_momentum(growth):
    """10 pts max — uses 1y stock CAGR."""
    sc = growth.get("Stock Price CAGR", {})
    y1 = sc.get("1 Year")
    y3 = sc.get("3 Years")
    if y1 is None and y3 is None: return 4
    s = 0.0
    if y1 is not None:
        if y1 >= 50: s += 5
        elif y1 >= 20: s += 4
        elif y1 >= 0:  s += 3
        elif y1 >= -25: s += 4  # bonus for cooling-off (better entry)
        else: s += 2
    if y3 is not None:
        if y3 >= 30: s += 5
        elif y3 >= 15: s += 4
        elif y3 >= 0: s += 2
        else: s += 1
    return min(max(s, 0), 10)


def score_promoter_inst(sh):
    """10 pts max."""
    p = sh.get("Promoters"); f = sh.get("FIIs") or 0; d = sh.get("DIIs") or 0
    s = 0.0
    if p is not None:
        if 50 <= p <= 75: s += 5
        elif 40 <= p < 50 or 75 < p <= 80: s += 3
        else: s += 1
    if f + d >= 25: s += 5
    elif f + d >= 12: s += 3
    elif f + d >= 5: s += 2
    return min(max(s, 0), 10)


def score_proscons(pros, cons):
    """5 pts max."""
    return max(-2, min(5, len(pros) - len(cons) + 2))


def rate(score):
    if score >= 75: return "STRONG BUY", "buy across 3 tranches"
    if score >= 65: return "BUY", "buy on dips / staggered"
    if score >= 50: return "ACCUMULATE", "small starter, add on weakness"
    if score >= 35: return "HOLD/WAIT", "no fresh buying; wait for setup"
    return "AVOID", "do not buy at CMP"


results = []
for t, d in PARSED.items():
    tr = d.get("top_ratios", {})
    g = d.get("growth", {})
    sh = d.get("shareholding", {})
    q = d.get("quarter", {})
    pros = d.get("pros", []); cons = d.get("cons", [])
    sec, mult, tag = SECTOR_MAP[t]

    qs = score_quality(tr, g, q)
    gs = score_growth(g, q)
    vs = score_valuation(tr, g)
    ms = score_momentum(g)
    ps = score_promoter_inst(sh)
    pcs = score_proscons(pros, cons)
    base = qs + gs + vs + ms + ps + pcs
    # sector adjust: additive ±6
    sec_adj = (mult - 1.0) * 24  # 1.25 -> +6, 1.15 -> +3.6, 1.0 -> 0
    final = round(base + sec_adj, 1)
    rating, action = rate(final)

    # red-flag detection
    flags = []
    pe = num(tr.get("Stock P/E"))
    pb = (num(tr.get("Current Price")) / num(tr.get("Book Value"))) if (num(tr.get("Book Value")) or 0) > 0 else None
    if pe and pe > 80: flags.append(f"P/E {pe:.0f} (very high)")
    if pe and pe > 50: flags.append(f"P/E {pe:.0f}")
    if pb and pb > 8: flags.append(f"P/B {pb:.1f} frothy")
    roe = num(tr.get("ROE"))
    if roe and roe < 6: flags.append(f"ROE {roe:.1f}% low")
    pg5 = (g.get("Compounded Profit Growth", {}) or {}).get("5 Years")
    pgt = (g.get("Compounded Profit Growth", {}) or {}).get("TTM")
    if pgt is not None and pgt < -25: flags.append(f"profit TTM {pgt:.0f}% sharp decline")
    np_ = q.get("Net Profit")
    if np_ is not None and np_ < 0: flags.append("Latest qtr loss")
    if sh.get("Promoters") is not None and sh["Promoters"] < 40:
        flags.append(f"Promoter only {sh['Promoters']:.0f}%")

    results.append({
        "ticker": t, "name": NAME[t], "sector": sec, "sector_mult": mult, "sector_tag": tag,
        "cmp": num(tr.get("Current Price")), "mcap_cr": num(tr.get("Market Cap")),
        "pe": pe, "pb": round(pb, 2) if pb else None,
        "roce": num(tr.get("ROCE")), "roe": roe,
        "sales5y": (g.get("Compounded Sales Growth", {}) or {}).get("5 Years"),
        "profit5y": pg5,
        "sales_ttm": (g.get("Compounded Sales Growth", {}) or {}).get("TTM"),
        "profit_ttm": pgt,
        "stock_1y": (g.get("Stock Price CAGR", {}) or {}).get("1 Year"),
        "promoter": sh.get("Promoters"), "fii": sh.get("FIIs"), "dii": sh.get("DIIs"),
        "scores": {"quality": qs, "growth": gs, "valuation": vs, "momentum": ms,
                   "promoter_inst": ps, "proscons": pcs, "sector_adj": round(sec_adj, 1),
                   "base": round(base, 1), "final": final},
        "rating": rating, "action": action,
        "pros": pros, "cons": cons, "flags": flags,
    })

results.sort(key=lambda r: -r["scores"]["final"])

(ROOT / "data" / "rate11_results.json").write_text(
    json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

# Print ranked summary
print(f"{'Rank':>4} {'Ticker':<11} {'CMP':>7} {'MCap':>7} {'P/E':>5} {'ROCE':>5} {'Final':>6}  {'Rating':<12}")
print("-" * 75)
for i, r in enumerate(results, 1):
    print(f"{i:>4} {r['ticker']:<11} {(r['cmp'] or 0):>7.1f} {(r['mcap_cr'] or 0):>7.0f} "
          f"{(r['pe'] or 0):>5.1f} {(r['roce'] or 0):>5.1f} {r['scores']['final']:>6.1f}  "
          f"{r['rating']:<12}")
