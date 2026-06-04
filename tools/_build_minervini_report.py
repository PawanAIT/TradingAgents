"""Build the human-readable minervini_stage2_uptrend.md report."""
import json
from pathlib import Path
from datetime import datetime

ROOT = Path('.')
data = json.loads((ROOT / 'data' / 'minervini_screen.json').read_text())

# As-of date = whatever the bulk of records report
asof = max((r['metrics']['as_of'] for r in data.values() if r.get('metrics')), default='?')

# Split buckets
pass8     = [r for r in data.values() if r['pass_all8']]
near_miss = [r for r in data.values() if r['passed_count'] == 7 and not r['pass_all8']]
no_data   = [r for r in data.values() if r['metrics'] is None]

# Sort by RS rank desc, then by % above 52w low desc
pass8.sort(key=lambda r: (-(r['rs_rank'] or 0), -(r['metrics']['pct_above_lo'] or 0)))
near_miss.sort(key=lambda r: (-(r['rs_rank'] or 0), -(r['metrics']['pct_above_lo'] or 0)))


def link_to_md(r):
    dd = r['universe'].get('deepdive')
    if not dd:
        return '—'
    rel = dd.replace('\\', '/')
    name = Path(dd).name
    return f'[{name}]({rel})'


def row(r, idx):
    m = r['metrics']
    u = r['universe']
    failed_keys = []
    if r['passed_count'] < 8:
        for k, v in r['criteria'].items():
            if not v and not k.startswith('3b'):
                # readable failure tag
                failed_keys.append(k.split('_', 1)[0])
    fail_tag = '' if r['pass_all8'] else f' (fails #{",".join(failed_keys)})'
    fno = '✓' if u.get('fno_eligible') else ''
    sector = (u.get('sector') or '')[:22]
    mcap = u.get('mcap_cr')
    mcap_s = f'{mcap:,.0f}' if mcap else '—'
    bonus_4m = '✓' if r['criteria'].get('3b_200_uptrend_4m') else ''
    return (
        f'| {idx} | {r["ticker"]} | {sector} | {mcap_s} | {fno} | '
        f'{m["price"]:.2f} | {m["sma50"] or 0:.0f} | {m["sma150"] or 0:.0f} | {m["sma200"] or 0:.0f} | '
        f'{m["pct_above_lo"]:.0f}% | {m["pct_below_hi"]:.0f}% | '
        f'{m["ret_3m"] or 0:.0f}% | {m["ret_12m"] or 0:.0f}% | '
        f'**{r["rs_rank"]}** | {bonus_4m} | {link_to_md(r)}{fail_tag} |'
    )


lines = []
lines.append('# Minervini Stage-2 Uptrend Screen')
lines.append('')
lines.append(f'**As-of:** {asof}  ')
lines.append(f'**Universe:** {len(data)} researched tickers '
             f'(`data/minervini_universe.json`)  ')
lines.append(f'**Source data:** yfinance daily OHLCV (adjusted)  ')
lines.append('')
lines.append('## What this screen checks (Mark Minervini, *Trade Like a Stock Market Wizard*)')
lines.append('')
lines.append('| # | Criterion |')
lines.append('|---|---|')
lines.append('| 1 | Price > **150-DMA** AND > **200-DMA** |')
lines.append('| 2 | **150-DMA > 200-DMA** |')
lines.append('| 3 | 200-DMA trending up **≥ 1 month** (bonus column = ≥ 4 months) |')
lines.append('| 4 | **50-DMA > 150-DMA AND > 200-DMA** |')
lines.append('| 5 | Price > **50-DMA** |')
lines.append('| 6 | Price ≥ **30 %** above 52-week low |')
lines.append('| 7 | Price within **25 %** of 52-week high |')
lines.append('| 8 | **RS rank ≥ 70** (IBD-style weighted return, percentile within this universe) |')
lines.append('')
lines.append('PASS = all 8 satisfied. Stocks here are in a textbook **Stage 2 uptrend** '
             'on the daily chart and are valid Minervini watch-list candidates.')
lines.append('')
lines.append(f'## Headline numbers')
lines.append('')
lines.append(f'- **{len(pass8)}** stocks pass all 8 criteria (Stage 2 confirmed)')
lines.append(f'- **{len(near_miss)}** stocks miss by exactly one (watchlist)')
lines.append(f'- **{len(no_data)}** stocks excluded (insufficient history / delisted / non-NSE id)')
fno_pass = sum(1 for r in pass8 if r['universe'].get('fno_eligible'))
lines.append(f'- **{fno_pass}** of the {len(pass8)} Stage-2 names are **F&O-eligible** (lot tradeable)')
lines.append('')
lines.append('### Top-10 by RS rank (Stage 2 pass)')
lines.append('')
lines.append('| # | Ticker | RS | Sector | 12m return | % below 52w high |')
lines.append('|---:|---|---:|---|---:|---:|')
for i, r in enumerate(pass8[:10], 1):
    m = r['metrics']
    sec = (r['universe'].get('sector') or '')[:24]
    lines.append(f'| {i} | **{r["ticker"]}** | {r["rs_rank"]} | {sec} | '
                 f'{m["ret_12m"] or 0:.0f}% | {m["pct_below_hi"]:.0f}% |')
lines.append('')

# Sector breakdown
from collections import Counter
sec_count = Counter((r['universe'].get('sector') or 'Unknown') for r in pass8)
lines.append('### Stage-2 sector breakdown')
lines.append('')
lines.append('| Sector | Count |')
lines.append('|---|---:|')
for sec, ct in sec_count.most_common():
    lines.append(f'| {sec} | {ct} |')
lines.append('')

# Detailed table headers (used twice)
def detail_header(title):
    lines.append(f'## {title}')
    lines.append('')
    lines.append('| # | Ticker | Sector | Mcap Cr | F&O | Price | 50-DMA | 150-DMA | 200-DMA | '
                 '% above 52w lo | % below 52w hi | 3m ret | 12m ret | **RS** | 200-DMA 4m↑ | Deep-dive MD |')
    lines.append('|---:|---|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---|')

# Full Stage-2 table
detail_header(f'Stage-2 uptrend — all {len(pass8)} names (sorted by RS rank desc)')
for i, r in enumerate(pass8, 1):
    lines.append(row(r, i))
lines.append('')

# Near-miss
detail_header(f'Near-miss (7 / 8) — {len(near_miss)} names')
for i, r in enumerate(near_miss, 1):
    lines.append(row(r, i))
lines.append('')

# F&O-only summary (Stage-2 pass + F&O eligible)
fno_pass_list = [r for r in pass8 if r['universe'].get('fno_eligible')]
lines.append(f'## F&O-tradeable Stage-2 names ({len(fno_pass_list)})')
lines.append('')
lines.append('(Subset of the table above, intersected with NSE F&O eligibility from `top500_ranked.json`.)')
lines.append('')
lines.append('| # | Ticker | RS | Sector | Lot size | Price | 12m ret |')
lines.append('|---:|---|---:|---|---:|---:|---:|')
for i, r in enumerate(fno_pass_list, 1):
    u = r['universe']; m = r['metrics']
    lines.append(f'| {i} | **{r["ticker"]}** | {r["rs_rank"]} | {(u.get("sector") or "")[:24]} | '
                 f'{u.get("lot_size_current") or "—"} | {m["price"]:.2f} | {m["ret_12m"] or 0:.0f}% |')
lines.append('')

# Excluded
lines.append(f'## Excluded ({len(no_data)} — insufficient price history)')
lines.append('')
lines.append(', '.join(f'`{r["ticker"]}`' for r in sorted(no_data, key=lambda x: x['ticker'])))
lines.append('')
lines.append('Most of these are 2025-26 IPOs (e.g. ANTHEM, GROWW, ICICIAMC, JSWCEMENT) that '
             'do not have 200 daily bars of history yet, plus a handful of non-NSE/internal ids.')
lines.append('')

lines.append('---')
lines.append('')
lines.append('## Method notes & caveats')
lines.append('')
lines.append('1. **RS rank** is computed using IBD\'s weighted return formula '
             '`2·R₃ₘ + R₆ₘ + R₉ₘ + R₁₂ₘ`, then percentile-ranked **within this 487-stock universe** '
             '(not vs the entire NSE). A rank of 70 here means "top-30 % momentum among researched names".')
lines.append('2. **200-DMA slope** is positive if the 200-DMA today is higher than 21 trading days ago. '
             'The 4-month bonus column (`✓`) flags stocks where the 200-DMA has been rising for ≥ 90 trading days '
             '— Minervini\'s "preferred" condition.')
lines.append('3. Prices use **auto-adjusted close** (yfinance), so splits and dividends are handled.')
lines.append('4. 52-week high/low use the trailing 252 trading days.')
lines.append('5. The screen is **technical only** — it deliberately ignores fundamentals, doc evidence and '
             'super-investor entries that drove the original baskets. Cross-reference with the per-stock '
             'deep-dive MD (rightmost column) before acting.')
lines.append('6. Last bar = **{}**. Re-run `python tools/screen_minervini.py` to refresh '
             '(cache lives in `data/price_history/*.parquet`, TTL = 3 days).'.format(asof))
lines.append('')

Path('minervini_stage2_uptrend.md').write_text('\n'.join(lines), encoding='utf-8')
print(f'Wrote minervini_stage2_uptrend.md ({Path("minervini_stage2_uptrend.md").stat().st_size:,} bytes)')
print()
print(f'Stage 2 (8/8): {len(pass8)}')
print(f'Near-miss 7/8: {len(near_miss)}')
print(f'F&O-eligible Stage-2: {len(fno_pass_list)}')
print()
print('=== Top 15 Stage-2 by RS ===')
for i, r in enumerate(pass8[:15], 1):
    m = r['metrics']; u = r['universe']
    print(f'  {i:>2}. {r["ticker"]:<14} RS={r["rs_rank"]:>2}  '
          f'12m={m["ret_12m"] or 0:>5.0f}%  '
          f'%belowHi={m["pct_below_hi"]:>4.1f}  '
          f'sec={(u.get("sector") or "")[:24]}')
