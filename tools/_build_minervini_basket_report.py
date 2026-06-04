"""Build minervini_buy_basket.md — the human-readable BUY basket report."""
import json
from pathlib import Path
from collections import defaultdict, Counter

j = json.loads(Path('data/minervini_buy_basket.json').read_text())
all86 = j['all_86_stage2']
keep  = j['buys_with_allocation']
drop  = j['buys_dropped_below_min']
cfg   = j['config']

asof = max((r['metrics']['as_of'] for r in all86 if r.get('metrics')), default='?')

by_verdict = defaultdict(list)
for r in all86:
    by_verdict[r['final_verdict']].append(r)

def md_link(r):
    dd = r.get('deepdive')
    if not dd:
        return '*(no deep-dive yet)*'
    rel = str(dd).replace('\\', '/')
    return f'[{Path(dd).name}]({rel})'

def reason_one_liner(r):
    """Pick the strongest pro from screener; fallback to score breakdown."""
    pros = r.get('pros') or []
    if pros:
        # Take the most concrete pro (first non-empty short one)
        for p in pros:
            if 8 < len(p) < 140:
                return p
        return pros[0][:140]
    return f"composite {r['composite']:.0f} | fund {r['fund_score']:.0f} | RS {r['rs_rank']}"

def risk_one_liner(r):
    cons = r.get('cons') or []
    if cons:
        for c in cons:
            if 8 < len(c) < 140:
                return c
        return cons[0][:140]
    return '—'

lines = []
lines.append('# Minervini Stage-2 BUY Basket — 100 % Capital Allocation')
lines.append('')
lines.append(f'**As-of:** {asof}  ')
lines.append(f'**Source screen:** [minervini_stage2_uptrend.md](minervini_stage2_uptrend.md) (86 stocks pass all 8 criteria)  ')
lines.append(f'**Fundamental scorer:** `tools/score_universe.py` (100-pt rubric, run on cached screener.in HTML)  ')
lines.append(f'**Methodology:** see bottom of file.')
lines.append('')

lines.append('## 1. Headline')
lines.append('')
lines.append(f'Out of the **86** stocks that pass Minervini\'s Trend Template, every one was re-scored '
             f'on a uniform 100-pt fundamental rubric, blended with the Minervini RS rank, and '
             f'cross-checked against any prior deep-dive verdict. The resulting calls:')
lines.append('')
lines.append('| Final verdict | Count | Action |')
lines.append('|---|---:|---|')
for v in ['STRONG_BUY', 'BUY', 'HOLD', 'AVOID']:
    n = len(by_verdict[v])
    action = {
        'STRONG_BUY': 'Core position — full weight',
        'BUY':        'Standard position',
        'HOLD':       'Watch — wait for either fundamentals to improve or pullback',
        'AVOID':      'Skip despite technical strength — fundamentals or prior research disagree',
    }[v]
    lines.append(f'| **{v}** | {n} | {action} |')
lines.append('')
lines.append(f'**BUY basket = {len(by_verdict["STRONG_BUY"])} STRONG_BUY + {len(by_verdict["BUY"])} BUY = '
             f'{len(by_verdict["STRONG_BUY"]) + len(by_verdict["BUY"])} candidates**, of which '
             f'**{len(keep)} get an actual allocation** (the remaining {len(drop)} are queued — see §5).')
lines.append('')

# 2. Top 10 picks
lines.append('## 2. Top 10 picks (by allocated weight)')
lines.append('')
lines.append('| Rank | Ticker | Weight | Sector | RS | Fund | Composite | F&O | Verdict |')
lines.append('|---:|---|---:|---|---:|---:|---:|:---:|---|')
for i, r in enumerate(keep[:10], 1):
    fno = '✓' if r['fno_eligible'] else ' '
    sec = (r['sector'] or 'Unk')[:22]
    lines.append(f'| {i} | **{r["ticker"]}** | **{r["weight_pct"]:.2f}%** | {sec} | {r["rs_rank"]} | '
                 f'{r["fund_score"]:.1f} | {r["composite"]:.1f} | {fno} | {r["final_verdict"]} |')
lines.append('')

# 3. Full allocated table
lines.append(f'## 3. Full BUY basket — {len(keep)} positions, 100 % capital')
lines.append('')
lines.append('| # | Ticker | **Weight** | Sector | RS | Fund | Comp | Verdict | Prior | F&O | Mcap Cr | Why BUY (top pro) | Key risk (top con) |')
lines.append('|---:|---|---:|---|---:|---:|---:|---|---|:---:|---:|---|---|')
for i, r in enumerate(keep, 1):
    fno = '✓' if r['fno_eligible'] else ' '
    sec = (r['sector'] or 'Unk')[:20]
    mcap = f'{r["mcap_cr"]:,.0f}' if r['mcap_cr'] else '—'
    prior = r['prior_verdict'] or '—'
    why  = reason_one_liner(r).replace('|', '\\|')
    risk = risk_one_liner(r).replace('|', '\\|')
    lines.append(f'| {i} | **{r["ticker"]}** | **{r["weight_pct"]:.2f}%** | {sec} | {r["rs_rank"]} | '
                 f'{r["fund_score"]:.1f} | {r["composite"]:.1f} | {r["final_verdict"]} | {prior} | {fno} | {mcap} | {why} | {risk} |')
lines.append('')

# 4. Sector breakdown
lines.append('## 4. Sector concentration')
lines.append('')
sec_w = defaultdict(float); sec_n = defaultdict(int); sec_tk = defaultdict(list)
for r in keep:
    s = r['sector'] or 'Unknown'
    sec_w[s] += r['weight_pct']; sec_n[s] += 1; sec_tk[s].append(r['ticker'])
lines.append('| Sector | Weight | # | Tickers |')
lines.append('|---|---:|---:|---|')
for s, w in sorted(sec_w.items(), key=lambda x: -x[1]):
    tks = ', '.join(f'`{t}`' for t in sec_tk[s])
    lines.append(f'| {s} | **{w:.2f}%** | {sec_n[s]} | {tks} |')
lines.append('')
lines.append(f'Sector cap = {cfg["MAX_SECTOR_PCT"]:.0f}% (rebalancer scales any sector breaching the cap '
             f'and redistributes pro-rata). Largest is **Capital Goods {sec_w["Capital Goods"]:.1f}%** — '
             f'the dominant theme of this run is the cap-goods / infra cycle. If you want lower '
             f'concentration, lower `MAX_SECTOR_PCT` in `tools/build_minervini_basket.py` and rerun.')
lines.append('')

# 5. Dropped (below min)
lines.append(f'## 5. BUY candidates dropped (below {cfg["MIN_POS_PCT"]:.1f}% min size) — {len(drop)}')
lines.append('')
lines.append('These passed the BUY threshold but their natural weight was below the minimum so they '
             'were excluded to keep the basket tight. They are valid **rotation candidates** — if any '
             'allocated name breaks down (loses Stage-2), drop it and slot in the highest-composite '
             'name from this queue.')
lines.append('')
lines.append('| # | Ticker | Composite | RS | Fund | Sector | Prior | F&O |')
lines.append('|---:|---|---:|---:|---:|---|---|:---:|')
for i, r in enumerate(sorted(drop, key=lambda x: -x['composite']), 1):
    fno = '✓' if r['fno_eligible'] else ' '
    sec = (r['sector'] or 'Unk')[:24]
    prior = r['prior_verdict'] or '—'
    lines.append(f'| {i} | {r["ticker"]} | {r["composite"]:.1f} | {r["rs_rank"]} | '
                 f'{r["fund_score"]:.1f} | {sec} | {prior} | {fno} |')
lines.append('')

# 6. F&O-only subset
fno_keep = [r for r in keep if r['fno_eligible']]
fno_w_tot = sum(r['weight_pct'] for r in fno_keep)
lines.append(f'## 6. F&O-tradeable subset — {len(fno_keep)} of {len(keep)}')
lines.append('')
lines.append(f'Per the user\'s standing preference, futures are the primary instrument. The F&O-eligible '
             f'subset of the BUY basket carries **{fno_w_tot:.1f}% of the basket weight**. If you want a '
             f'**100% F&O basket**, scale these up by `100/{fno_w_tot:.1f}` = '
             f'{100/fno_w_tot if fno_w_tot else 0:.2f}x and apply the same caps.')
lines.append('')
lines.append('| # | Ticker | Cash weight | F&O scaled | RS | Sector |')
lines.append('|---:|---|---:|---:|---:|---|')
scale = 100 / fno_w_tot if fno_w_tot else 1
for i, r in enumerate(fno_keep, 1):
    sec = (r['sector'] or 'Unk')[:22]
    lines.append(f'| {i} | **{r["ticker"]}** | {r["weight_pct"]:.2f}% | '
                 f'**{r["weight_pct"]*scale:.2f}%** | {r["rs_rank"]} | {sec} |')
lines.append('')

# 7. HOLD list
holds = sorted(by_verdict['HOLD'], key=lambda r: -r['composite'])
lines.append(f'## 7. HOLD — {len(holds)}  (watch only, no allocation)')
lines.append('')
lines.append('| # | Ticker | Composite | RS | Fund | Prior | Sector | Reason |')
lines.append('|---:|---|---:|---:|---:|---|---|---|')
for i, r in enumerate(holds, 1):
    sec = (r['sector'] or 'Unk')[:22]
    prior = r['prior_verdict'] or '—'
    reason = ''
    if prior == 'SELL' and r['composite'] >= 70:
        reason = 'Prior SELL downgraded to HOLD by strong tech+fund'
    elif r['composite'] >= 50:
        reason = 'Borderline — needs one quarter to confirm'
    else:
        reason = 'Moderate fundamentals despite Stage-2'
    lines.append(f'| {i} | {r["ticker"]} | {r["composite"]:.1f} | {r["rs_rank"]} | '
                 f'{r["fund_score"]:.1f} | {prior} | {sec} | {reason} |')
lines.append('')

# 8. AVOID list - the "fail" bucket
avoids = sorted(by_verdict['AVOID'], key=lambda r: -r['composite'])
lines.append(f'## 8. AVOID — {len(avoids)}  (Stage-2 technically, but DO NOT BUY)')
lines.append('')
lines.append('These names PASS the 8-rule technical screen but have either a prior **SELL** verdict from '
             'doc-grounded research or a weak fundamental score. In Minervini\'s framework these are '
             '"late stage" or "fakeout" moves — momentum-chasing them is high-risk. Each is annotated '
             'with the failure reason.')
lines.append('')
lines.append('| # | Ticker | Comp | RS | Fund | Prior | Sector | Why AVOID |')
lines.append('|---:|---|---:|---:|---:|---|---|---|')
for i, r in enumerate(avoids, 1):
    sec = (r['sector'] or 'Unk')[:22]
    prior = r['prior_verdict'] or '—'
    if prior == 'SELL':
        why = 'Prior doc-grounded research flagged SELL'
    elif r['fund_score'] < 40:
        why = f'Weak fundamentals (fund score {r["fund_score"]:.0f})'
    else:
        why = 'Multiple flags — see deep-dive'
    lines.append(f'| {i} | {r["ticker"]} | {r["composite"]:.1f} | {r["rs_rank"]} | '
                 f'{r["fund_score"]:.1f} | {prior} | {sec} | {why} |')
lines.append('')

# 9. Methodology
lines.append('---')
lines.append('')
lines.append('## 9. Methodology')
lines.append('')
lines.append('### Step A — Technical screen (already done)')
lines.append(f'All 512 researched tickers were filtered through Mark Minervini\'s 8-rule Trend Template. '
             f'**86** pass all 8. See [minervini_stage2_uptrend.md](minervini_stage2_uptrend.md).')
lines.append('')
lines.append('### Step B — Fundamentals scoring (this run)')
lines.append('Every one of the 86 was re-scored on the existing 100-pt rubric '
             '(`tools/score_universe.py`) which weights:')
lines.append('')
lines.append('| Pillar | Max pts | What it measures |')
lines.append('|---|---:|---|')
lines.append('| Growth | 22 | Sales 5y CAGR + Profit 5y CAGR + TTM PAT YoY |')
lines.append('| Quality | 18 | ROCE + ROE 5y avg + pros-cons net count |')
lines.append('| Valuation | 13 | PEG-style P/E vs growth + P/B + Dividend Yield |')
lines.append('| Balance sheet | 10 | Operating margin + dividend payout sustainability |')
lines.append('| Institutional | 9 | FII + DII level vs 30% baseline |')
lines.append('| Promoter | 9 | Holding % (40-75% sweet spot) |')
lines.append('| Momentum (price) | 9 | 1y + 3y stock CAGR (consistency-weighted) |')
lines.append('| F&O tradeability | 10 | Eligible + lot + contract value |')
lines.append('')
lines.append('### Step C — Composite and verdict')
lines.append('')
lines.append(f'`composite = {cfg["W_FUND"]:.2f} × fundamental_score + {cfg["W_MOMO"]:.2f} × RS_rank`')
lines.append('')
lines.append(f'| Composite | RS | Prior verdict | → Final |')
lines.append(f'|---|---|---|---|')
lines.append(f'| ≥ {cfg["STRONG_BUY_COMP"]} | ≥ {cfg["STRONG_BUY_RS"]} | not SELL | **STRONG_BUY** |')
lines.append(f'| ≥ {cfg["BUY_COMP"]} | any | not SELL | **BUY** |')
lines.append(f'| ≥ {cfg["HOLD_COMP"]} | any | any | **HOLD** |')
lines.append(f'| < {cfg["HOLD_COMP"]} | any | any | **AVOID** |')
lines.append(f'| any | any | SELL (prior) | **AVOID** (unless very high tech) |')
lines.append('')

lines.append('### Step D — Allocation')
lines.append('')
lines.append(f'1. **Weight = composite ^ {cfg["CONVEXITY_K"]}** — convexity slightly amplifies the leaders. ')
lines.append(f'2. Normalise to sum to 100%. ')
lines.append(f'3. Cap any single position at **{cfg["MAX_POS_PCT"]:.0f}%** (excess redistributed). ')
lines.append(f'4. Cap any sector at **{cfg["MAX_SECTOR_PCT"]:.0f}%** (sector scaled down + redistributed to other sectors pro-rata). ')
lines.append(f'5. Drop positions < **{cfg["MIN_POS_PCT"]:.1f}%** (rolled into surviving names pro-rata). ')
lines.append(f'6. Re-cap until stable, then renormalise. ')
lines.append('')

lines.append('### Caveats')
lines.append('')
lines.append('- **RS is in-universe.** A rank of 90 means top-10 % of the 487 stocks we have price data for, '
             'not pan-NSE.')
lines.append('- **Fundamentals are HTML-scraped from cached screener.in pages.** The cache is from various '
             'dates in May 2026. Critical data points (latest quarter, latest concall) should be verified '
             'before a large buy.')
lines.append('- **The basket is technicals-led.** It deliberately blends in fundamentals to filter out '
             'momentum fakeouts, but it is NOT a long-term value basket. The Minervini framework assumes '
             'you will exit any name that breaks Stage 2 (price falls below 50-DMA or 200-DMA starts '
             'rolling over), regardless of fundamentals.')
lines.append('- **No stop-losses computed here.** For each name, use ATR(20) × 2 below entry or the '
             '50-DMA, whichever is tighter. See `tools/add_technical_levels.py` for an automated pass.')
lines.append('- **F&O sizing not done here.** This basket is cash equity. For a leveraged F&O version, see '
             'section 6 — or use `tools/enrich_fno.py` to add lot/margin/expiry data.')
lines.append('')
lines.append('### Re-run')
lines.append('```')
lines.append('# 1. Refresh prices + technical screen')
lines.append('python tools\\screen_minervini.py')
lines.append('# 2. Re-map verdicts to fresh Stage-2 list')
lines.append('python tools\\_map_stage2_verdicts.py')
lines.append('# 3. Re-score + re-allocate basket')
lines.append('python tools\\build_minervini_basket.py')
lines.append('# 4. Re-render this report')
lines.append('python tools\\_build_minervini_basket_report.py')
lines.append('```')

Path('minervini_buy_basket.md').write_text('\n'.join(lines), encoding='utf-8')
print(f'Wrote minervini_buy_basket.md ({Path("minervini_buy_basket.md").stat().st_size:,} bytes)')
