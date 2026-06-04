"""
Build the Stage-2 BUY basket and allocate 100% of capital.

Pipeline:
  1. Score every Stage-2 stock using tools/score_universe.score_stock
     (uses cached screener.in HTML; outputs 0-100 fundamental score).
  2. Combine fresh score with existing verdict (if any) from prior basket files
     and the Minervini RS rank from the technical screen.
  3. Assign a final verdict on a uniform rubric:

         STRONG_BUY: composite >= 70 AND RS >= 80 AND prior verdict not SELL
         BUY       : composite >= 55 AND prior verdict not SELL
         HOLD      : composite >= 40   (or BUY/STRONG_BUY downgraded by prior SELL)
         AVOID     : everything else

     where composite = 0.65 * fundamental_score + 0.35 * RS_normalised(0-100).

  4. BUY basket = STRONG_BUY + BUY rows. Allocate 100% of capital using:

       weight_raw  = composite ** 1.5                     # convexity favours leaders
       weight_pct  = weight_raw / sum(weight_raw)
       cap each position at 8% (excess redistributed)
       cap each sector at 35%  (excess redistributed within sector via scale-down)
       drop positions < 1.5%   (excess redistributed to remaining)

  5. Write data/minervini_buy_basket.json + minervini_buy_basket.md
"""
from __future__ import annotations
import json, sys
from pathlib import Path
from collections import defaultdict
from copy import deepcopy

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.score_universe import score_stock

# Tuning constants
W_FUND          = 0.65   # weight on fundamentals (0-100)
W_MOMO          = 0.35   # weight on RS rank (0-100)
STRONG_BUY_COMP = 70
STRONG_BUY_RS   = 80
BUY_COMP        = 55
HOLD_COMP       = 40
MAX_POS_PCT     = 8.0
MAX_SECTOR_PCT  = 35.0
MIN_POS_PCT     = 1.5
CONVEXITY_K     = 1.5


def load_stage2():
    return json.loads((ROOT / 'data' / 'minervini_stage2_with_verdicts.json').read_text())


def score_one(rec: dict) -> dict:
    """Run the 100-pt fundamental scorer on one Stage-2 record."""
    stock = {
        'ticker': rec['ticker'],
        'cached_page_path': str(ROOT / 'data' / 'screener_pages' / f'{rec["ticker"]}.html'),
        'fno_eligible': rec.get('fno_eligible', False),
        'lot_size_current': None,  # missing here is fine; F&O bonus only
        'contract_value_inr': None,
    }
    return score_stock(stock)


def final_verdict(comp: float, rs: int, prior_v: str | None) -> str:
    if prior_v == 'SELL':
        if comp >= STRONG_BUY_COMP and rs >= 90:
            return 'HOLD'  # technicals very strong override SELL to HOLD only
        return 'AVOID'
    if comp >= STRONG_BUY_COMP and rs >= STRONG_BUY_RS:
        return 'STRONG_BUY'
    if comp >= BUY_COMP:
        return 'BUY'
    if comp >= HOLD_COMP:
        return 'HOLD'
    return 'AVOID'


def main():
    stage2 = load_stage2()
    print(f'Scoring {len(stage2)} Stage-2 stocks ...')
    out = []
    for i, r in enumerate(stage2, 1):
        s = score_one(r)
        fund_score = s['score_total']                            # 0-100
        rs         = r['rs_rank']                                # 1-99
        composite  = round(W_FUND * fund_score + W_MOMO * rs, 2)
        verdict    = final_verdict(composite, rs, r.get('verdict'))
        row = {
            'ticker':       r['ticker'],
            'sector':       r['sector'],
            'mcap_cr':      r.get('mcap_cr'),
            'fno_eligible': r.get('fno_eligible', False),
            'rs_rank':      rs,
            'fund_score':   fund_score,
            'composite':    composite,
            'prior_verdict':r.get('verdict'),
            'prior_source': r.get('v_source'),
            'final_verdict': verdict,
            'metrics':      r['metrics'],
            'deepdive':     r.get('deepdive'),
            'pros':         (s.get('pros') or [])[:5],
            'cons':         (s.get('cons') or [])[:5],
            'score_components': s.get('score_components'),
            'screener_classification': s.get('screener_classification'),
        }
        out.append(row)
        if i % 10 == 0:
            print(f'  {i}/{len(stage2)} done')

    # ---- allocation: pick BUY + STRONG_BUY ----------------------------------
    buys = [r for r in out if r['final_verdict'] in ('BUY', 'STRONG_BUY')]
    buys.sort(key=lambda r: -r['composite'])
    print(f'\nVerdict distribution:')
    from collections import Counter
    for v, n in Counter(r['final_verdict'] for r in out).most_common():
        print(f'  {v:<12} {n}')
    print(f'\nBUY basket size: {len(buys)}')

    # raw convex weights
    for r in buys:
        r['w_raw'] = max(r['composite'], 0) ** CONVEXITY_K
    total = sum(r['w_raw'] for r in buys) or 1.0
    for r in buys:
        r['weight_pct'] = round(r['w_raw'] / total * 100, 3)

    # cap single position 8% (redistribute excess to others pro-rata)
    def cap_and_redistribute(rows, key_name, cap, attr_get):
        # bucket index -> excess applied iteratively until none exceeds cap
        for _ in range(50):
            excess = 0.0
            uncapped = []
            for r in rows:
                if r['weight_pct'] > cap:
                    excess += r['weight_pct'] - cap
                    r['weight_pct'] = cap
                else:
                    uncapped.append(r)
            if excess < 0.01 or not uncapped:
                break
            tot_unc = sum(r['weight_pct'] for r in uncapped) or 1.0
            for r in uncapped:
                r['weight_pct'] += excess * r['weight_pct'] / tot_unc

    cap_and_redistribute(buys, 'pos', MAX_POS_PCT, lambda r: True)

    # sector cap: if any sector > MAX_SECTOR_PCT, scale that sector down,
    # redistribute pro-rata to other sectors
    for _ in range(50):
        sec_sum = defaultdict(float)
        for r in buys:
            sec_sum[r['sector'] or 'Unknown'] += r['weight_pct']
        over = {s: v for s, v in sec_sum.items() if v > MAX_SECTOR_PCT}
        if not over:
            break
        for s, v in over.items():
            scale = MAX_SECTOR_PCT / v
            for r in buys:
                if (r['sector'] or 'Unknown') == s:
                    r['weight_pct'] *= scale
        # redistribute the freed weight to other sectors pro-rata
        freed = sum(v - MAX_SECTOR_PCT for v in over.values())
        others = [r for r in buys if (r['sector'] or 'Unknown') not in over]
        if not others:
            break
        tot_oth = sum(r['weight_pct'] for r in others) or 1.0
        for r in others:
            r['weight_pct'] += freed * r['weight_pct'] / tot_oth
        # re-apply position cap
        cap_and_redistribute(buys, 'pos', MAX_POS_PCT, lambda r: True)

    # drop sub-min positions and redistribute to remaining pro-rata
    keep, drop = [], []
    for r in buys:
        (keep if r['weight_pct'] >= MIN_POS_PCT else drop).append(r)
    if drop:
        dropped_weight = sum(r['weight_pct'] for r in drop)
        tot_keep = sum(r['weight_pct'] for r in keep) or 1.0
        for r in keep:
            r['weight_pct'] += dropped_weight * r['weight_pct'] / tot_keep
        # re-apply caps
        cap_and_redistribute(keep, 'pos', MAX_POS_PCT, lambda r: True)
    for r in drop:
        r['weight_pct'] = 0.0
        r['dropped'] = 'below min position size'

    # final renormalisation (caps may have introduced rounding)
    tot = sum(r['weight_pct'] for r in keep) or 1.0
    for r in keep:
        r['weight_pct'] = round(r['weight_pct'] * 100 / tot, 3)
    keep.sort(key=lambda r: -r['weight_pct'])

    # Persist
    final = {
        'all_86_stage2': out,
        'buys_with_allocation': keep,
        'buys_dropped_below_min': drop,
        'config': {
            'W_FUND': W_FUND, 'W_MOMO': W_MOMO,
            'STRONG_BUY_COMP': STRONG_BUY_COMP, 'STRONG_BUY_RS': STRONG_BUY_RS,
            'BUY_COMP': BUY_COMP, 'HOLD_COMP': HOLD_COMP,
            'MAX_POS_PCT': MAX_POS_PCT, 'MAX_SECTOR_PCT': MAX_SECTOR_PCT,
            'MIN_POS_PCT': MIN_POS_PCT, 'CONVEXITY_K': CONVEXITY_K,
        },
    }
    Path(ROOT / 'data' / 'minervini_buy_basket.json').write_text(json.dumps(final, indent=2, default=str))
    print(f'\nSaved data/minervini_buy_basket.json')
    print(f'\nFinal allocated positions: {len(keep)} (dropped {len(drop)})')
    print(f'Sum of weights: {sum(r["weight_pct"] for r in keep):.2f}%')
    return final


if __name__ == '__main__':
    main()
