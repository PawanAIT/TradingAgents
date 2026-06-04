"""
Pattern-detection pass on the Minervini BUY basket.

For each of the 40 allocated BUY-basket tickers, load the cached daily parquet
and screen for low-risk entry patterns:

  TIGHT_PIVOT       Last 5-7 day range <= 3.5% of price, near 52w high, vol drying
  VCP               3+ progressively-tighter pullbacks over last 6-12 weeks
  CUP_HANDLE        U-shape cup (depth 12-35%, 6-15w) + small handle in upper third
  FLAT_BASE         Last 5-7 week range <= 15% after a >=20% advance
  PB_50DMA          Recent pullback to 50-DMA, bounced, 50-DMA still rising
  HIGH_TIGHT_FLAG   12w return >=100% + 3-5w shallow consolidation (<=25%)

Output:
  data/minervini_entry_patterns.json
  minervini_entry_setups.md   (ranked actionable list)
"""
from __future__ import annotations
import json
from pathlib import Path
from dataclasses import dataclass, asdict, field

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PRICE_DIR = ROOT / 'data' / 'price_history'
BASKET    = ROOT / 'data' / 'minervini_buy_basket.json'
OUT_JSON  = ROOT / 'data' / 'minervini_entry_patterns.json'


def load_prices(ticker: str) -> pd.DataFrame | None:
    p = PRICE_DIR / f'{ticker}.parquet'
    if not p.exists():
        return None
    df = pd.read_parquet(p)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    return df


def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df['sma10']  = df['Close'].rolling(10).mean()
    df['ema21']  = df['Close'].ewm(span=21, adjust=False).mean()
    df['sma50']  = df['Close'].rolling(50).mean()
    df['sma150'] = df['Close'].rolling(150).mean()
    df['sma200'] = df['Close'].rolling(200).mean()

    # True range + ATR(20)
    h, l, c = df['High'], df['Low'], df['Close']
    pc = c.shift(1)
    tr = pd.concat([(h - l), (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    df['atr20'] = tr.rolling(20).mean()
    df['atr20_pct'] = df['atr20'] / c * 100

    # 5-day high-low range / price (current tightness)
    df['range5_pct'] = (df['High'].rolling(5).max() - df['Low'].rolling(5).min()) / c * 100
    df['range10_pct'] = (df['High'].rolling(10).max() - df['Low'].rolling(10).min()) / c * 100

    # Volume dry-up: last 5d vs prior 20d
    df['vol_avg20'] = df['Volume'].rolling(20).mean()
    df['vol_avg5']  = df['Volume'].rolling(5).mean()
    df['vol_dryup_ratio'] = df['vol_avg5'] / df['vol_avg20']

    # 252d high/low
    df['hi252']  = df['High'].rolling(252, min_periods=60).max()
    df['lo252']  = df['Low'].rolling(252, min_periods=60).min()
    df['pct_from_hi'] = (df['Close'] / df['hi252'] - 1) * 100
    df['pct_from_lo'] = (df['Close'] / df['lo252'] - 1) * 100

    return df


def find_swings(close: pd.Series, lookback: int = 60, n_smooth: int = 3) -> list[tuple[int, float, str]]:
    """Crude swing-point finder: local maxima/minima with smoothing."""
    s = close.iloc[-lookback:].rolling(n_smooth, center=True).mean().dropna()
    pts = []
    for i in range(1, len(s) - 1):
        prev, cur, nxt = s.iloc[i - 1], s.iloc[i], s.iloc[i + 1]
        if cur >= prev and cur >= nxt:
            pts.append((s.index[i], float(close.loc[s.index[i]]), 'H'))
        elif cur <= prev and cur <= nxt:
            pts.append((s.index[i], float(close.loc[s.index[i]]), 'L'))
    # Dedup alternations: keep only true H/L flips
    dedup = []
    for pt in pts:
        if not dedup or dedup[-1][2] != pt[2]:
            dedup.append(pt)
        else:
            # Same type: keep the more extreme
            if pt[2] == 'H' and pt[1] > dedup[-1][1]:
                dedup[-1] = pt
            elif pt[2] == 'L' and pt[1] < dedup[-1][1]:
                dedup[-1] = pt
    return dedup


# ------------------ Pattern detectors ----------------------------------------


def detect_tight_pivot(df: pd.DataFrame) -> dict | None:
    """Last 5-7 days extremely tight near 52w high."""
    last = df.iloc[-1]
    if pd.isna(last['range5_pct']) or pd.isna(last['pct_from_hi']):
        return None
    if last['range5_pct'] <= 3.5 and last['pct_from_hi'] >= -6.0:
        # bonus: volume dry-up
        vol_ok = (not pd.isna(last['vol_dryup_ratio'])) and last['vol_dryup_ratio'] <= 1.0
        quality = 8.5 + (0.5 if vol_ok else 0) + (0.5 if last['pct_from_hi'] >= -2 else 0)
        if last['range5_pct'] <= 2.0:
            quality += 0.5
        entry = float(df['High'].iloc[-5:].max() * 1.003)
        stop  = float(df['Low'].iloc[-5:].min() * 0.99)
        risk_pct = (entry - stop) / entry * 100
        return dict(
            pattern='TIGHT_PIVOT',
            quality=round(min(10, quality), 1),
            entry=round(entry, 2),
            stop=round(stop, 2),
            risk_pct=round(risk_pct, 2),
            note=f'{last["range5_pct"]:.1f}% 5d range; vol_ratio={last["vol_dryup_ratio"]:.2f}; {last["pct_from_hi"]:+.1f}% from 52w hi',
        )
    return None


def detect_pullback_50dma(df: pd.DataFrame) -> dict | None:
    """Within last 7 days touched within 2% of 50-DMA, closed above 21-EMA, 50-DMA rising."""
    if len(df) < 60:
        return None
    last7 = df.iloc[-7:]
    if last7['sma50'].isna().any():
        return None
    # Test: any day's low within 2% of 50-DMA
    touched = ((last7['Low'] / last7['sma50']) - 1).abs().min() <= 0.02
    if not touched:
        return None
    # 50-DMA rising
    sma50_rising = df['sma50'].iloc[-1] > df['sma50'].iloc[-21]
    # Closed above 21-EMA today
    above_ema21 = df['Close'].iloc[-1] > df['ema21'].iloc[-1]
    if not (sma50_rising and above_ema21):
        return None
    # Price above 50-DMA today (bounced)
    if df['Close'].iloc[-1] <= df['sma50'].iloc[-1]:
        return None
    quality = 7.5
    if df['Close'].iloc[-1] >= df['ema21'].iloc[-1] * 1.005:
        quality += 0.5
    # Stop: 50-DMA - 1*ATR
    entry = float(df['Close'].iloc[-1])
    stop  = float(df['sma50'].iloc[-1] - df['atr20'].iloc[-1])
    risk_pct = (entry - stop) / entry * 100
    if risk_pct > 12:  # too far from stop
        return None
    return dict(
        pattern='PB_50DMA',
        quality=round(quality, 1),
        entry=round(entry, 2),
        stop=round(stop, 2),
        risk_pct=round(risk_pct, 2),
        note=f'Touched 50-DMA {last7["Low"].min():.0f}, bounced; 50-DMA={df["sma50"].iloc[-1]:.0f} rising',
    )


def detect_flat_base(df: pd.DataFrame) -> dict | None:
    """Last 5-7 week range <= 15% after a >=20% advance in prior 8-12 weeks."""
    if len(df) < 80:
        return None
    base = df.iloc[-30:]                      # ~6 weeks
    base_hi, base_lo = base['High'].max(), base['Low'].min()
    base_range = (base_hi - base_lo) / base_lo * 100
    if base_range > 15 or base_range < 4:     # 4-15 % is the sweet range
        return None
    # Prior advance
    prior = df.iloc[-80:-30]
    if prior.empty:
        return None
    advance = (prior['Close'].iloc[-1] / prior['Close'].iloc[0] - 1) * 100
    if advance < 20:
        return None
    # Stage-2 sanity: must be above 50-DMA today
    if df['Close'].iloc[-1] < df['sma50'].iloc[-1]:
        return None
    quality = 7.0
    if base_range <= 10: quality += 0.5
    if base_range <= 7:  quality += 0.5
    if advance >= 40:    quality += 0.5
    entry = float(base_hi * 1.005)
    stop  = float(base_lo * 0.99)
    risk_pct = (entry - stop) / entry * 100
    return dict(
        pattern='FLAT_BASE',
        quality=round(quality, 1),
        entry=round(entry, 2),
        stop=round(stop, 2),
        risk_pct=round(risk_pct, 2),
        note=f'6w base range {base_range:.1f}% after +{advance:.0f}% prior advance',
    )


def detect_cup_handle(df: pd.DataFrame) -> dict | None:
    """U-shape cup (depth 12-35%, 6-15 weeks) + small handle in upper third."""
    if len(df) < 80:
        return None
    swings = find_swings(df['Close'], lookback=90)
    highs = [s for s in swings if s[2] == 'H']
    lows  = [s for s in swings if s[2] == 'L']
    if len(highs) < 2 or len(lows) < 1:
        return None
    left_h = highs[0]
    # Find lowest swing low between left_h and the next high
    intervening_lows = [l for l in lows if l[0] > left_h[0]]
    if not intervening_lows:
        return None
    cup_low = min(intervening_lows, key=lambda x: x[1])
    rights = [h for h in highs if h[0] > cup_low[0]]
    if not rights:
        return None
    right_h = max(rights, key=lambda x: x[1])
    depth = (left_h[1] - cup_low[1]) / left_h[1] * 100
    if not (10 <= depth <= 40):
        return None
    # Cup duration
    cup_days = (right_h[0] - left_h[0]).days
    if not (30 <= cup_days <= 130):
        return None
    # Right high within 8% of left high
    if abs(right_h[1] - left_h[1]) / left_h[1] > 0.08:
        return None
    # Handle: pullback after right_h, depth 3-15% in upper third of cup
    post_right = df.loc[right_h[0]:]
    if len(post_right) < 4:
        return None
    handle_lo = float(post_right['Low'].min())
    handle_depth = (right_h[1] - handle_lo) / right_h[1] * 100
    if not (3 <= handle_depth <= 15):
        return None
    upper_third = left_h[1] - (left_h[1] - cup_low[1]) / 3
    if handle_lo < upper_third:
        return None
    quality = 7.5 + min(1.5, (40 - depth) / 20)
    entry = float(right_h[1] * 1.005)
    stop  = float(handle_lo * 0.99)
    risk_pct = (entry - stop) / entry * 100
    return dict(
        pattern='CUP_HANDLE',
        quality=round(min(10, quality), 1),
        entry=round(entry, 2),
        stop=round(stop, 2),
        risk_pct=round(risk_pct, 2),
        note=f'Cup depth {depth:.0f}% over {cup_days}d; handle {handle_depth:.0f}% pullback',
    )


def detect_vcp(df: pd.DataFrame) -> dict | None:
    """3+ contractions, each tighter than the previous; near pivot now."""
    if len(df) < 60:
        return None
    swings = find_swings(df['Close'], lookback=80)
    if len(swings) < 5:
        return None
    # Extract pullback %s: between each H and following L
    pullbacks = []
    for i in range(len(swings) - 1):
        a, b = swings[i], swings[i + 1]
        if a[2] == 'H' and b[2] == 'L':
            pct = (a[1] - b[1]) / a[1] * 100
            pullbacks.append((a[0], b[0], pct))
    if len(pullbacks) < 3:
        return None
    last3 = pullbacks[-3:]
    # Must be progressively smaller
    if not (last3[0][2] > last3[1][2] > last3[2][2]):
        return None
    # Latest pullback should be small (<8%)
    if last3[-1][2] > 8 or last3[-1][2] < 1.5:
        return None
    # Current tightness check
    last5 = df.iloc[-5:]
    if (last5['High'].max() - last5['Low'].min()) / df['Close'].iloc[-1] > 0.08:
        return None
    quality = 8.0
    if last3[-1][2] <= 4: quality += 0.5
    if last3[-1][2] <= 2.5: quality += 0.5
    if df['vol_dryup_ratio'].iloc[-1] <= 1.0: quality += 0.5
    entry = float(df['High'].iloc[-10:].max() * 1.003)
    stop  = float(df['Low'].iloc[-10:].min() * 0.99)
    risk_pct = (entry - stop) / entry * 100
    return dict(
        pattern='VCP',
        quality=round(min(10, quality), 1),
        entry=round(entry, 2),
        stop=round(stop, 2),
        risk_pct=round(risk_pct, 2),
        note=f'{len(pullbacks)} pullbacks; last3 depths {last3[0][2]:.1f}%>{last3[1][2]:.1f}%>{last3[2][2]:.1f}%',
    )


def detect_high_tight_flag(df: pd.DataFrame) -> dict | None:
    """12w return >=100% then 3-5w shallow consolidation (<=25%)."""
    if len(df) < 80:
        return None
    p_now = df['Close'].iloc[-1]
    # Run period: prior 8-12 weeks before the consolidation
    cons = df.iloc[-25:]    # ~5 weeks
    cons_hi, cons_lo = cons['High'].max(), cons['Low'].min()
    cons_depth = (cons_hi - cons_lo) / cons_hi * 100
    if cons_depth > 25:
        return None
    # 12 weeks ago price
    if len(df) < 60:
        return None
    p_12w = df['Close'].iloc[-60]
    run = (p_now / p_12w - 1) * 100
    if run < 100:
        return None
    quality = 9.0
    entry = float(cons_hi * 1.005)
    stop  = float(cons_lo * 0.99)
    risk_pct = (entry - stop) / entry * 100
    if risk_pct > 18:
        return None
    return dict(
        pattern='HIGH_TIGHT_FLAG',
        quality=round(quality, 1),
        entry=round(entry, 2),
        stop=round(stop, 2),
        risk_pct=round(risk_pct, 2),
        note=f'+{run:.0f}% in 12w then {cons_depth:.0f}% consolidation',
    )


PATTERNS = [
    ('HIGH_TIGHT_FLAG', detect_high_tight_flag),  # rarest, highest quality
    ('VCP',             detect_vcp),
    ('CUP_HANDLE',      detect_cup_handle),
    ('TIGHT_PIVOT',     detect_tight_pivot),
    ('FLAT_BASE',       detect_flat_base),
    ('PB_50DMA',        detect_pullback_50dma),
]


def best_setup(df: pd.DataFrame) -> dict | None:
    """Run all detectors; return the highest-quality pattern."""
    results = []
    for _, fn in PATTERNS:
        r = fn(df)
        if r:
            results.append(r)
    if not results:
        return None
    return max(results, key=lambda r: r['quality'])


def classify_no_setup(df: pd.DataFrame) -> dict:
    """For stocks without a clean pattern, classify the chart state for actionability."""
    last = df.iloc[-1]
    sma50 = float(last['sma50']) if not pd.isna(last['sma50']) else None
    sma21 = float(last['ema21']) if not pd.isna(last['ema21']) else None
    p     = float(last['Close'])
    rng10 = float(last['range10_pct']) if not pd.isna(last['range10_pct']) else None

    if sma50 is None:
        return {'state': 'INSUFFICIENT_DATA', 'note': 'need more bars'}

    pct_above_50 = (p / sma50 - 1) * 100
    pct_above_21 = (p / sma21 - 1) * 100 if sma21 else None

    if pct_above_50 > 12:
        # Wait for pullback to 21-EMA or 50-DMA
        wait_lvl = sma21 if sma21 else sma50
        return {
            'state':    'EXTENDED',
            'note':     f'{pct_above_50:+.1f}% above 50-DMA — too extended to chase',
            'wait_for': f'pullback to 21-EMA ~{wait_lvl:.0f} or tight 5-day range <4%',
            'wait_price': round(float(wait_lvl), 2),
        }
    if pct_above_50 < -2:
        return {
            'state': 'BELOW_50DMA',
            'note':  f'{pct_above_50:.1f}% below 50-DMA — Stage-2 in question',
            'wait_for': 'reclaim 50-DMA and 3-day hold above before re-entry',
            'wait_price': round(float(sma50), 2),
        }
    # In the middle — waiting for a base to form
    if rng10 and rng10 > 8:
        return {
            'state': 'CHOPPY',
            'note':  f'10-day range {rng10:.1f}% — no clean base yet',
            'wait_for': 'tightening to <5% range or pullback to 21-EMA',
            'wait_price': round(float(sma21), 2) if sma21 else None,
        }
    return {
        'state': 'CONSOLIDATING',
        'note':  f'Mild consolidation but no defined pivot yet',
        'wait_for': 'breakout above last 10-day high on volume',
        'wait_price': round(float(df['High'].iloc[-10:].max()), 2),
    }


def main():
    basket = json.loads(BASKET.read_text())
    keep = basket['buys_with_allocation']
    rows = []
    no_setup = []
    for r in keep:
        t = r['ticker']
        df = load_prices(t)
        if df is None or len(df) < 60:
            no_setup.append({'ticker': t, 'state': 'NO_DATA',
                             'weight_pct': r['weight_pct'], 'rs_rank': r['rs_rank'],
                             'sector': r['sector']})
            continue
        df = add_indicators(df)
        s = best_setup(df)
        last = df.iloc[-1]
        common = dict(
            ticker=t,
            weight_pct=r['weight_pct'],
            rs_rank=r['rs_rank'],
            composite=r['composite'],
            sector=r['sector'],
            fno_eligible=r['fno_eligible'],
            price=round(float(last['Close']), 2),
            sma50=round(float(last['sma50']), 2) if not pd.isna(last['sma50']) else None,
            sma21=round(float(last['ema21']), 2) if not pd.isna(last['ema21']) else None,
            pct_from_hi=round(float(last['pct_from_hi']), 2),
            atr20_pct=round(float(last['atr20_pct']), 2) if not pd.isna(last['atr20_pct']) else None,
            target_20pct=round(float(last['Close']) * 1.20, 2),
        )
        if s:
            s.update(common)
            rows.append(s)
        else:
            classification = classify_no_setup(df)
            classification.update(common)
            no_setup.append(classification)
    rows.sort(key=lambda r: (-r['quality'], r.get('risk_pct') or 99))

    Path(OUT_JSON).write_text(json.dumps({'setups': rows, 'no_setup': no_setup}, indent=2))
    print(f'Setups found: {len(rows)}')
    print(f'No clean pattern (classified): {len(no_setup)}')
    print()
    print('=== Actionable setups ===')
    print(f'{"Ticker":<13} {"Pattern":<17} {"Q":>4}  {"Entry":>9}  {"Stop":>9}  {"Risk%":>6}  '
          f'{"Price":>9}  {"%fromHi":>8}')
    print('-' * 100)
    for s in rows:
        print(f'{s["ticker"]:<13} {s["pattern"]:<17} {s["quality"]:>4.1f}  {s["entry"]:>9.2f}  '
              f'{s["stop"]:>9.2f}  {s["risk_pct"]:>5.2f}%  {s["price"]:>9.2f}  {s["pct_from_hi"]:>7.1f}%')
    print()
    print('=== No clean setup — state breakdown ===')
    from collections import Counter
    for state, n in Counter(r['state'] for r in no_setup).most_common():
        print(f'  {state:<18} {n}')
    print()
    print('=== EXTENDED stocks (wait for pullback) ===')
    for r in sorted([r for r in no_setup if r['state'] == 'EXTENDED'], key=lambda x: -x['weight_pct']):
        print(f'  {r["ticker"]:<13} price={r["price"]:>8.2f}  wait_for_pullback_to=~{r.get("wait_price",0):>8.2f}  '
              f'(~{(r.get("wait_price",0)/r["price"]-1)*100:+.1f}%)')


if __name__ == '__main__':
    main()
