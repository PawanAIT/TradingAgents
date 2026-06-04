"""Rate the 4 stocks (VEDL, ADANIGREEN, TDPOWERSYS, GRWRHITECH) using the
same framework as rate_11_epc.py + sector regime adjust."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSED = json.loads((ROOT / "data" / "rate4_parsed.json").read_text(encoding="utf-8"))

SECTOR_MAP = {
    "VEDL":       ("Metals - Mining / Non-Ferrous", 1.15, "TAILWIND"),
    "ADANIGREEN": ("Power - Renewables", 1.25, "STRONG-TAILWIND"),
    "TDPOWERSYS": ("Power Equipment", 1.25, "STRONG-TAILWIND"),
    "GRWRHITECH": ("Speciality Films (niche)", 1.10, "TAILWIND"),
}
NAME = {"VEDL":"Vedanta (post-demerger)","ADANIGREEN":"Adani Green Energy",
        "TDPOWERSYS":"TD Power Systems","GRWRHITECH":"Garware Hi-Tech Films"}


def num(s):
    if s is None: return None
    s = str(s).replace(",", "").replace("\u20b9", "").replace("%", "").replace("Cr.", "").strip()
    if s in ("", "-", "NaN", "None"): return None
    try: return float(s)
    except: return None


def score_quality(tr, growth, q):
    roce = num(tr.get("ROCE")); roe = num(tr.get("ROE")); opm = num(q.get("OPM %"))
    s = 0.0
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
    return min(max(s, 0), 30)


def score_growth(growth, q):
    sg = growth.get("Compounded Sales Growth", {})
    pg = growth.get("Compounded Profit Growth", {})
    s5 = sg.get("5 Years"); s3 = sg.get("3 Years"); st = sg.get("TTM")
    p5 = pg.get("5 Years"); p3 = pg.get("3 Years"); pt = pg.get("TTM")
    s = 0.0
    def band(v, hi, mi, lo):
        if v is None: return 0
        if v >= hi: return 6
        if v >= mi: return 4
        if v >= lo: return 2
        if v >= 0:  return 1
        return -2
    s += band(s5 or s3 or st, 25, 15, 8)
    s += band(p5 or p3 or pt, 30, 18, 10)
    s += band(st, 25, 12, 5)
    s += band(pt, 30, 15, 5)
    if p5 and p5 >= 40: s += 4
    elif p5 and p5 >= 25: s += 2
    if pt is not None and pt <= -25: s -= 3
    return min(max(s, 0), 25)


def score_valuation(tr, growth):
    pe = num(tr.get("Stock P/E"))
    bv = num(tr.get("Book Value")); cmp_ = num(tr.get("Current Price"))
    pb = (cmp_ / bv) if (bv or 0) > 0 and cmp_ else None
    pg = growth.get("Compounded Profit Growth", {})
    g = pg.get("5 Years") or pg.get("3 Years") or pg.get("TTM") or 0
    s = 0.0
    if pe is None or pe < 0: s += 4
    elif pe < 10: s += 10
    elif pe < 18: s += 8
    elif pe < 30: s += 6
    elif pe < 45: s += 3
    elif pe < 70: s += 1
    else: s += 0
    if pe and g and g > 0:
        peg = pe / g
        if peg < 0.6: s += 3
        elif peg < 1.0: s += 2
        elif peg > 2.0: s -= 2
    if pb is not None:
        if pb < 1.5: s += 4
        elif pb < 3.5: s += 3
        elif pb < 6: s += 1
        elif pb >= 9: s -= 3
    return min(max(s, 0), 20)


def score_momentum(growth):
    sc = growth.get("Stock Price CAGR", {})
    y1 = sc.get("1 Year"); y3 = sc.get("3 Years")
    s = 0.0
    if y1 is not None:
        if y1 >= 50: s += 5
        elif y1 >= 20: s += 4
        elif y1 >= 0: s += 3
        elif y1 >= -25: s += 4
        else: s += 2
    if y3 is not None:
        if y3 >= 30: s += 5
        elif y3 >= 15: s += 4
        elif y3 >= 0: s += 2
        else: s += 1
    return min(max(s, 0), 10)


def score_promoter_inst(sh):
    p = sh.get("Promoters"); f = sh.get("FIIs") or 0; d = sh.get("DIIs") or 0
    s = 0.0
    if p is not None:
        if 50 <= p <= 75: s += 5
        elif 40 <= p < 50 or 75 < p <= 80: s += 3
        elif 25 <= p < 40: s += 2  # low promoter ok if institutional cover
        else: s += 1
    if f + d >= 35: s += 5
    elif f + d >= 25: s += 4
    elif f + d >= 12: s += 3
    elif f + d >= 5: s += 2
    return min(max(s, 0), 10)


def score_proscons(pros, cons):
    return max(-2, min(5, len(pros) - len(cons) + 2))


def rate(score):
    if score >= 75: return "STRONG BUY", "buy across 3 tranches"
    if score >= 65: return "BUY", "buy on dips / staggered"
    if score >= 50: return "ACCUMULATE", "small starter, add on weakness"
    if score >= 35: return "HOLD/WAIT", "no fresh buying; wait for setup"
    return "AVOID", "do not buy at CMP"


results = []
for t, d in PARSED.items():
    tr = d.get("top_ratios", {}); g = d.get("growth", {})
    sh = d.get("shareholding", {}); q = d.get("quarter", {})
    pros = d.get("pros", []); cons = d.get("cons", [])
    sec, mult, tag = SECTOR_MAP[t]
    qs = score_quality(tr, g, q); gs = score_growth(g, q); vs = score_valuation(tr, g)
    ms = score_momentum(g); ps = score_promoter_inst(sh); pcs = score_proscons(pros, cons)
    base = qs + gs + vs + ms + ps + pcs
    sec_adj = (mult - 1.0) * 24
    final = round(base + sec_adj, 1)
    rating, action = rate(final)
    pe = num(tr.get("Stock P/E"))
    pb = (num(tr.get("Current Price")) / num(tr.get("Book Value"))) if (num(tr.get("Book Value")) or 0) > 0 else None
    results.append({
        "ticker": t, "name": NAME[t], "sector": sec, "sector_mult": mult, "sector_tag": tag,
        "cmp": num(tr.get("Current Price")), "mcap_cr": num(tr.get("Market Cap")),
        "pe": pe, "pb": round(pb, 2) if pb else None,
        "roce": num(tr.get("ROCE")), "roe": num(tr.get("ROE")),
        "scores": {"quality": qs, "growth": gs, "valuation": vs, "momentum": ms,
                   "promoter_inst": ps, "proscons": pcs, "sector_adj": round(sec_adj, 1),
                   "base": round(base, 1), "final": final},
        "rating": rating, "action": action,
    })

results.sort(key=lambda r: -r["scores"]["final"])
(ROOT / "data" / "rate4_results.json").write_text(
    json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"{'Rank':>4} {'Ticker':<12} {'CMP':>8} {'MCap':>9} {'P/E':>6} {'ROCE':>6} {'ROE':>6} {'Final':>6}  {'Rating':<12}")
print("-" * 85)
for i, r in enumerate(results, 1):
    print(f"{i:>4} {r['ticker']:<12} {(r['cmp'] or 0):>8.1f} {(r['mcap_cr'] or 0):>9.0f} "
          f"{(r['pe'] or 0):>6.1f} {(r['roce'] or 0):>6.1f} {(r['roe'] or 0):>6.1f} "
          f"{r['scores']['final']:>6.1f}  {r['rating']:<12}")
print("\nComponent breakdown:")
for r in results:
    sc = r['scores']
    print(f"  {r['ticker']:<12}  Q={sc['quality']:>4.1f}/30  G={sc['growth']:>4.1f}/25  "
          f"V={sc['valuation']:>4.1f}/20  M={sc['momentum']:>4.1f}/10  "
          f"P+I={sc['promoter_inst']:>4.1f}/10  pc={sc['proscons']:>4.1f}/5  "
          f"sec={sc['sector_adj']:>+5.1f}  ->  {sc['final']}")
