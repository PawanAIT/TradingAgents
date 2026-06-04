"""
Minervini Stage-2 Uptrend screener (Mark Minervini's Trend Template).

For every ticker in our researched universe (data/minervini_universe.json):

  1. Price > 150-DMA AND > 200-DMA
  2. 150-DMA > 200-DMA
  3. 200-DMA trending up >= 1 month  (>=21 trading days)
       PLUS: bonus check for 4-5 months trend (>=90 trading days)
  4. 50-DMA > 150-DMA AND > 200-DMA
  5. Price > 50-DMA
  6. Price >= 30% above 252d low
  7. Price within 25% of 252d high     (price >= 0.75 * 252d_high)
  8. IBD-style relative-strength rank >= 70  (percentile within universe)

PASS = all 8 satisfied.
NEAR-MISS = 7 of 8 satisfied (interesting watchlist).

Outputs:
  data/minervini_screen.json   - full machine-readable result for every ticker
  minervini_stage2_uptrend.md  - human-readable basket report
"""
from __future__ import annotations
import json, time, math, sys
from pathlib import Path
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import yfinance as yf

ROOT          = Path(__file__).resolve().parent.parent
UNIVERSE_PATH = ROOT / 'data' / 'minervini_universe.json'
PRICE_CACHE   = ROOT / 'data' / 'price_history'
OUT_JSON      = ROOT / 'data' / 'minervini_screen.json'
OUT_MD        = ROOT / 'minervini_stage2_uptrend.md'
CACHE_DAYS    = 3        # re-use cached files newer than this
LOOKBACK_DAYS = 400      # ~16 months calendar -> ~280 trading days

PRICE_CACHE.mkdir(parents=True, exist_ok=True)


def yf_symbol(ticker: str) -> str:
    """NSE symbol with .NS suffix; .BO fallback handled at fetch time."""
    return f'{ticker}.NS'


def load_universe() -> dict:
    return json.loads(UNIVERSE_PATH.read_text())


def fetch_history(ticker: str, force: bool = False) -> pd.DataFrame | None:
    """Fetch daily OHLCV (adjusted) with on-disk cache."""
    cache = PRICE_CACHE / f'{ticker}.parquet'
    if cache.exists() and not force:
        age_days = (time.time() - cache.stat().st_mtime) / 86400
        if age_days < CACHE_DAYS:
            try:
                df = pd.read_parquet(cache)
                if len(df) >= 220:
                    return df
            except Exception:
                pass

    end   = datetime.utcnow() + timedelta(days=1)
    start = end - timedelta(days=LOOKBACK_DAYS)

    for suffix in ('.NS', '.BO'):
        try:
            df = yf.download(
                f'{ticker}{suffix}',
                start=start.strftime('%Y-%m-%d'),
                end=end.strftime('%Y-%m-%d'),
                interval='1d',
                auto_adjust=True,
                progress=False,
                threads=False,
            )
            if df is None or df.empty or len(df) < 60:
                continue
            # Multi-index columns -> flatten
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df.rename(columns=str.title)[['Open', 'High', 'Low', 'Close', 'Volume']]
            df.index = pd.to_datetime(df.index)
            df.to_parquet(cache)
            return df
        except Exception as e:
            print(f'    [warn] {ticker}{suffix}: {e}', file=sys.stderr)
            continue
    return None


def compute_metrics(df: pd.DataFrame) -> dict | None:
    """Return all numbers needed for the 8 criteria."""
    if df is None or len(df) < 220:
        return None
    close = df['Close'].astype(float)
    if close.isna().all():
        return None
    last_idx = close.last_valid_index()
    if last_idx is None:
        return None

    # Moving averages
    sma50  = close.rolling(50,  min_periods=50).mean()
    sma150 = close.rolling(150, min_periods=150).mean()
    sma200 = close.rolling(200, min_periods=200).mean()

    price  = float(close.loc[last_idx])
    m50    = float(sma50.loc[last_idx])  if not math.isnan(sma50.loc[last_idx])  else float('nan')
    m150   = float(sma150.loc[last_idx]) if not math.isnan(sma150.loc[last_idx]) else float('nan')
    m200   = float(sma200.loc[last_idx]) if not math.isnan(sma200.loc[last_idx]) else float('nan')

    # 200-DMA slope: now vs 21 / 90 trading days ago (using the SMA itself)
    sma200_clean = sma200.dropna()
    slope_1m = slope_4m = float('nan')
    if len(sma200_clean) >= 22:
        slope_1m = float(sma200_clean.iloc[-1] - sma200_clean.iloc[-22])
    if len(sma200_clean) >= 91:
        slope_4m = float(sma200_clean.iloc[-1] - sma200_clean.iloc[-91])

    # 52-week high/low (last ~252 trading days)
    window = close.iloc[-252:]
    hi52   = float(window.max())
    lo52   = float(window.min())
    pct_from_lo = (price / lo52 - 1.0) * 100.0 if lo52 > 0 else float('nan')
    pct_from_hi = (price / hi52 - 1.0) * 100.0 if hi52 > 0 else float('nan')  # <=0 means below high

    # IBD weighted return: 2*Q1 + Q2 + Q3 + Q4 where Qn = ret over n*63 days
    def ret(n):
        if len(close) < n + 1:
            return None
        p0 = float(close.iloc[-(n + 1)])
        if p0 <= 0 or math.isnan(p0):
            return None
        return (price / p0) - 1.0

    r63, r126, r189, r252 = ret(63), ret(126), ret(189), ret(252)
    if None in (r63, r126, r189, r252):
        ibd_weighted = None
    else:
        ibd_weighted = 2.0 * r63 + r126 + r189 + r252

    return {
        'as_of':        last_idx.strftime('%Y-%m-%d'),
        'price':        round(price, 2),
        'sma50':        round(m50, 2)  if not math.isnan(m50)  else None,
        'sma150':       round(m150, 2) if not math.isnan(m150) else None,
        'sma200':       round(m200, 2) if not math.isnan(m200) else None,
        'sma200_slope_1m': round(slope_1m, 4) if not math.isnan(slope_1m) else None,
        'sma200_slope_4m': round(slope_4m, 4) if not math.isnan(slope_4m) else None,
        'hi_52w':       round(hi52, 2),
        'lo_52w':       round(lo52, 2),
        'pct_above_lo': round(pct_from_lo, 2),
        'pct_below_hi': round(-pct_from_hi, 2),  # report as positive % below
        'ret_3m':       round(r63 * 100, 2)  if r63  is not None else None,
        'ret_6m':       round(r126 * 100, 2) if r126 is not None else None,
        'ret_9m':       round(r189 * 100, 2) if r189 is not None else None,
        'ret_12m':      round(r252 * 100, 2) if r252 is not None else None,
        'ibd_weighted': ibd_weighted,
    }


def evaluate(m: dict, rs_rank: int) -> dict:
    """Evaluate the 8 Minervini criteria. Returns dict of bools + pass count."""
    if m is None:
        return {'criteria': {}, 'passed_count': 0, 'pass_all8': False}

    p, m50, m150, m200 = m['price'], m['sma50'], m['sma150'], m['sma200']
    c = {}
    c['1_price_gt_150_200']  = (m150 is not None and m200 is not None and p > m150 and p > m200)
    c['2_150_gt_200']        = (m150 is not None and m200 is not None and m150 > m200)
    c['3_200_uptrend_1m']    = (m['sma200_slope_1m'] is not None and m['sma200_slope_1m'] > 0)
    c['3b_200_uptrend_4m']   = (m['sma200_slope_4m'] is not None and m['sma200_slope_4m'] > 0)
    c['4_50_gt_150_200']     = (m50 is not None and m150 is not None and m200 is not None and m50 > m150 and m50 > m200)
    c['5_price_gt_50']       = (m50 is not None and p > m50)
    c['6_30pct_above_low']   = (m['pct_above_lo'] is not None and m['pct_above_lo'] >= 30)
    c['7_within_25pct_high'] = (m['pct_below_hi'] is not None and m['pct_below_hi'] <= 25)
    c['8_rs_rank_ge_70']     = (rs_rank is not None and rs_rank >= 70)

    # The 8 official criteria (3b is bonus only, not in the pass-count)
    core_keys = [k for k in c if not k.startswith('3b')]
    passed = sum(1 for k in core_keys if c[k])
    return {
        'criteria': c,
        'passed_count': passed,
        'pass_all8': passed == 8,
    }


def main():
    universe = load_universe()
    tickers  = sorted(universe.keys())
    print(f'Universe: {len(tickers)} tickers')

    metrics  = {}
    failures = []
    for i, t in enumerate(tickers, 1):
        if i % 25 == 0 or i == 1:
            print(f'  [{i:>3}/{len(tickers)}] fetching {t} ...')
        df = fetch_history(t)
        m  = compute_metrics(df)
        if m is None:
            failures.append(t)
        metrics[t] = m

    print(f'\nFetched {len(metrics) - len(failures)} / {len(tickers)}  (failed: {len(failures)})')
    if failures[:10]:
        print('  sample failures:', failures[:10])

    # Compute IBD percentile rank within the universe
    have_ibd = [(t, m['ibd_weighted']) for t, m in metrics.items() if m and m['ibd_weighted'] is not None]
    have_ibd.sort(key=lambda x: x[1])
    n = len(have_ibd)
    rs_rank = {}
    for idx, (t, _) in enumerate(have_ibd):
        # percentile 1-99 (IBD-style)
        pct = int(round((idx + 1) / n * 99))
        rs_rank[t] = max(1, min(99, pct))

    # Build full result
    result = {}
    for t in tickers:
        m   = metrics.get(t)
        rs  = rs_rank.get(t)
        ev  = evaluate(m, rs)
        result[t] = {
            'ticker':   t,
            'universe': universe[t],
            'metrics':  m,
            'rs_rank':  rs,
            **ev,
        }

    OUT_JSON.write_text(json.dumps(result, indent=2, default=str))
    print(f'\nSaved {OUT_JSON}')

    # Summary stats
    pass_all = [r for r in result.values() if r['pass_all8']]
    pass_7   = [r for r in result.values() if r['passed_count'] == 7 and not r['pass_all8']]
    print(f'\n=== SUMMARY ===')
    print(f'  Stage-2 (8/8 criteria): {len(pass_all)}')
    print(f'  Near-miss   (7/8)     : {len(pass_7)}')
    print(f'  Insufficient data     : {sum(1 for r in result.values() if r["metrics"] is None)}')


if __name__ == '__main__':
    main()
