"""Inspect ATH/proximity + earnings momentum for top BUY-basket picks."""
import json
from pathlib import Path

basket = json.loads(Path('data/minervini_buy_basket.json').read_text())
keep   = basket['buys_with_allocation']

# Look at top 10 + MCX + BSE specifically
focus = {r['ticker']: r for r in keep[:15]}
focus.setdefault('MCX', next((r for r in keep if r['ticker'] == 'MCX'), None))
focus.setdefault('BSE', next((r for r in keep if r['ticker'] == 'BSE'), None))

print(f'{"Ticker":<14} {"Price":>10} {"52w Hi":>10} {"52w Lo":>10}  '
      f'{"%belowHi":>9}  {"%aboveLo":>9}  {"3m":>6}  {"6m":>6}  {"9m":>6}  {"12m":>6}  '
      f'{"RS":>3}  {"P/E":>6}  {"PB":>6}  Pros')
print('-' * 180)

for t, r in focus.items():
    if not r:
        print(f'{t} -- not in basket')
        continue
    m = r['metrics']
    tr = r.get('score_components', {})
    # Get P/E and P/B from the score components / pros
    pros_str = ' | '.join((r.get('pros') or [])[:2])[:80]
    # Try to extract P/E and P/B from valuation component if present
    val = (r.get('score_components') or {}).get('valuation', {})
    pe = val.get('pe_used') or val.get('pe') or '—'
    pb = val.get('pb_used') or val.get('pb') or '—'
    print(f'{t:<14} {m["price"]:>10.2f} {m["hi_52w"]:>10.2f} {m["lo_52w"]:>10.2f}  '
          f'{m["pct_below_hi"]:>8.1f}%  {m["pct_above_lo"]:>8.1f}%  '
          f'{m["ret_3m"] or 0:>5.0f}%  {m["ret_6m"] or 0:>5.0f}%  '
          f'{m["ret_9m"] or 0:>5.0f}%  {m["ret_12m"] or 0:>5.0f}%  '
          f'{r["rs_rank"]:>3}  {str(pe):>6}  {str(pb):>6}  {pros_str}')
