"""
Step I - Technical-levels overlay on the geo-adjusted BUY basket.

For each of the 54 BUY tickers:
  1. Resolve the right yfinance symbol (try TICKER.NS first, then TICKER.BO,
     then bare TICKER).
  2. Pull ~400 days of daily OHLCV.
  3. Compute the standard technical stack: EMA20, SMA50, SMA200, RSI(14),
     MACD/MACD-signal, ATR(14).
  4. Derive concrete trade levels:
       * Buy zone   - either "Buy now Rs.X-Y" (CMP within +/-3% of EMA20)
                      or "Wait Rs.X-Y" (extended) or "Wait reclaim Rs.X" (broken).
       * Stop       - max of (CMP - 2*ATR), (recent 60-day swing low * 0.99);
                      if CMP > SMA50, also clip stop above SMA50 * 0.98.
       * Target T1  - either next-resistance (recent 60-day swing high)
                      if CMP < swing_high*0.97, else CMP + 2*ATR.
       * Risk:Reward = (T1 - CMP) / (CMP - Stop).
       * Trend tag  - "Trending" / "Uptrend (pullback)" / "LT-up, ST-weak"
                      / "Below 200d - reset".
  5. Append technical columns to the geo-adjusted basket and write
     ``<out_md>``  +  ``data/<out_json>``.

Inputs : ``data/next250_buy_basket_geo.json``
Outputs: ``next250_buy_basket_geo_tech.md`` + ``data/next250_buy_basket_geo_tech.json``

This tool is **deterministic for a given fetch date** - re-run any time market data
moves. Yahoo Finance is the single source of truth here; the deep-dive MDs
remain unchanged.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import warnings
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional

warnings.filterwarnings("ignore")

import pandas as pd
import yfinance as yf
from stockstats import wrap as stockstats_wrap


REPO = Path(__file__).resolve().parents[1]
SUFFIXES = [".NS", ".BO", ""]
YEAR_BARS = 252
LOOKBACK_DAYS = 420  # ~1.5y so SMA200 is well-warmed


def fetch_ohlcv(ticker: str, end_date: datetime) -> tuple[Optional[str], Optional[pd.DataFrame]]:
    """Try .NS -> .BO -> bare. Return (symbol_used, df) or (None, None)."""
    start = (end_date - timedelta(days=LOOKBACK_DAYS)).strftime("%Y-%m-%d")
    end = (end_date + timedelta(days=2)).strftime("%Y-%m-%d")
    for suf in SUFFIXES:
        sym = ticker + suf
        try:
            df = yf.download(
                sym,
                start=start,
                end=end,
                progress=False,
                auto_adjust=False,
                threads=False,
            )
            if df is None or df.empty or len(df) < 60:
                continue
            # yfinance sometimes returns a multi-index column frame
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df[["Open", "High", "Low", "Close", "Volume"]].dropna()
            if len(df) < 60:
                continue
            return sym, df
        except Exception as exc:  # noqa: BLE001 - yfinance throws many shapes
            print(f"  {sym}: fetch failed ({exc})", file=sys.stderr)
            continue
    return None, None


def technical_summary(df: pd.DataFrame) -> dict:
    sd = stockstats_wrap(df.copy())
    # Trigger indicator columns
    _ = sd["close_20_ema"]
    _ = sd["close_50_sma"]
    _ = sd["close_200_sma"]
    _ = sd["rsi_14"]
    _ = sd["macd"]
    _ = sd["macds"]
    _ = sd["atr_14"]

    cmp_ = float(df["Close"].iloc[-1])
    ema20 = float(sd["close_20_ema"].iloc[-1])
    sma50 = float(sd["close_50_sma"].iloc[-1])
    sma200 = float(sd["close_200_sma"].iloc[-1])
    rsi = float(sd["rsi_14"].iloc[-1])
    atr = float(sd["atr_14"].iloc[-1])
    macd_v = float(sd["macd"].iloc[-1])
    macd_s = float(sd["macds"].iloc[-1])

    recent = df.tail(60)
    swing_high = float(recent["High"].max())
    swing_low = float(recent["Low"].min())

    yr_high = float(df.tail(YEAR_BARS)["High"].max())
    yr_low = float(df.tail(YEAR_BARS)["Low"].min())

    above_200 = cmp_ > sma200
    above_50 = cmp_ > sma50
    above_20 = cmp_ > ema20

    if above_200 and above_50 and above_20:
        trend = "Trending"
    elif above_200 and above_50:
        trend = "Uptrend (pullback)"
    elif above_200:
        trend = "LT-up, ST-weak"
    else:
        trend = "Below 200d - reset"

    if rsi >= 70:
        rsi_tag = f"RSI {rsi:.0f} OB"
    elif rsi <= 30:
        rsi_tag = f"RSI {rsi:.0f} OS"
    else:
        rsi_tag = f"RSI {rsi:.0f}"

    macd_dir = "MACD+" if macd_v > macd_s else "MACD-"

    pct_above_ema20 = (cmp_ - ema20) / ema20 * 100.0

    if pct_above_ema20 > 5.0:
        # Extended; wait for pullback to ema20 zone
        zone_lo = ema20 * 0.99
        zone_hi = ema20 * 1.02
        buy_action = f"Wait Rs.{zone_lo:.0f}-{zone_hi:.0f}"
        buy_lo = zone_lo
        buy_hi = zone_hi
    elif pct_above_ema20 < -5.0:
        if above_200:
            # Pullback within long-term uptrend - acceptable to nibble
            buy_action = f"Buy Rs.{cmp_*0.99:.0f}-{cmp_*1.02:.0f} (oversold)"
            buy_lo = cmp_ * 0.99
            buy_hi = cmp_ * 1.02
        else:
            buy_action = f"Wait reclaim Rs.{ema20:.0f}"
            buy_lo = ema20
            buy_hi = ema20 * 1.02
    else:
        buy_action = f"Buy Rs.{cmp_*0.99:.0f}-{cmp_*1.02:.0f}"
        buy_lo = cmp_ * 0.99
        buy_hi = cmp_ * 1.02

    atr_stop = cmp_ - 2.0 * atr
    stop = atr_stop
    if above_50:
        # don't risk below SMA50 either - tighter of the two
        stop = max(stop, sma50 * 0.98)
    # never above the recent swing low
    stop = min(stop, swing_low * 0.99)
    # but never crazy-tight - at least 5% below CMP
    stop = min(stop, cmp_ * 0.95)

    if cmp_ < swing_high * 0.97:
        target1 = swing_high
    else:
        target1 = cmp_ + 2.0 * atr

    risk = max(cmp_ - stop, 1e-6)
    reward = max(target1 - cmp_, 0.0)
    rr = reward / risk

    pos_52w = (cmp_ - yr_low) / max(yr_high - yr_low, 1e-6) * 100.0

    if above_200 and above_50 and above_20:
        ma_tag = "A200/A50/A20"
    elif above_200 and above_50:
        ma_tag = "A200/A50"
    elif above_200:
        ma_tag = "A200"
    else:
        ma_tag = "B200"

    return dict(
        cmp=cmp_,
        ema20=ema20,
        sma50=sma50,
        sma200=sma200,
        rsi=rsi,
        atr=atr,
        macd=macd_v,
        macd_s=macd_s,
        macd_dir=macd_dir,
        swing_high=swing_high,
        swing_low=swing_low,
        yr_high=yr_high,
        yr_low=yr_low,
        pos_52w=pos_52w,
        above_200=above_200,
        above_50=above_50,
        above_20=above_20,
        trend=trend,
        rsi_tag=rsi_tag,
        ma_tag=ma_tag,
        buy_action=buy_action,
        buy_lo=buy_lo,
        buy_hi=buy_hi,
        stop=stop,
        target1=target1,
        rr=rr,
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--geo-json", default="data/next250_buy_basket_geo.json")
    ap.add_argument("--out-md", default="next250_buy_basket_geo_tech.md")
    ap.add_argument("--out-json", default="data/next250_buy_basket_geo_tech.json")
    ap.add_argument("--asof", default=None,
                    help="YYYY-MM-DD; defaults to today.")
    ap.add_argument("--md-only", action="store_true",
                    help="Skip yfinance pull; reload existing --out-json and rewrite --out-md.")
    args = ap.parse_args()

    if args.md_only:
        out_json = REPO / args.out_json
        rows = json.loads(out_json.read_text(encoding="utf-8"))
        asof_str = next((r.get("tech_asof") for r in rows if r.get("tech_asof")), None)
        asof = datetime.strptime(asof_str, "%Y-%m-%d") if asof_str else datetime.now()
        failed = [r["ticker"] for r in rows if not r.get("tech")]
        print(f"[I] md-only rewrite using {out_json} (asof {asof:%Y-%m-%d}) - {len(rows)} rows, {len(failed)} failed")
        write_markdown(rows, REPO / args.out_md, asof, failed)
        print(f"  wrote {REPO / args.out_md}")
        return 0

    asof = (
        datetime.strptime(args.asof, "%Y-%m-%d")
        if args.asof else datetime.now()
    )

    geo_path = REPO / args.geo_json
    rows = json.loads(geo_path.read_text(encoding="utf-8"))
    print(f"[I] starting technical pull on {len(rows)} BUY-rated stocks (asof {asof:%Y-%m-%d})")

    enriched = []
    failed = []
    for i, r in enumerate(rows, 1):
        ticker = r["ticker"]
        sym, df = fetch_ohlcv(ticker, asof)
        if df is None:
            print(f"  {i:>2}. {ticker:<12} FAIL  no clean OHLCV")
            failed.append(ticker)
            r2 = dict(r)
            r2["tech"] = None
            r2["tech_symbol_used"] = None
            enriched.append(r2)
            continue
        try:
            t = technical_summary(df)
        except Exception as exc:  # noqa: BLE001
            print(f"  {i:>2}. {ticker:<12} FAIL  indicator calc: {exc}")
            failed.append(ticker)
            r2 = dict(r)
            r2["tech"] = None
            r2["tech_symbol_used"] = sym
            enriched.append(r2)
            continue
        r2 = dict(r)
        r2["tech"] = t
        r2["tech_symbol_used"] = sym
        r2["tech_asof"] = asof.strftime("%Y-%m-%d")
        enriched.append(r2)
        print(
            f"  {i:>2}. {ticker:<12} {sym:<14} CMP Rs.{t['cmp']:>8.2f}  "
            f"{t['ma_tag']:<14} {t['rsi_tag']:<10} {t['trend']:<22} "
            f"stop Rs.{t['stop']:.0f}  T1 Rs.{t['target1']:.0f}  RR {t['rr']:.1f}"
        )
        time.sleep(0.4)  # be polite to Yahoo

    out_json = REPO / args.out_json
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(enriched, indent=2), encoding="utf-8")
    print(f"  wrote {out_json}")

    write_markdown(enriched, REPO / args.out_md, asof, failed)
    print(f"  wrote {REPO / args.out_md}")
    print(f"[I] DONE  ok: {len(rows)-len(failed)}  failed: {len(failed)}")
    return 0


def _fmt_money(x: float) -> str:
    if x >= 10000:
        return f"Rs.{x:,.0f}"
    if x >= 100:
        return f"Rs.{x:.0f}"
    return f"Rs.{x:.1f}"


def _md_link(label: str, row: dict) -> str:
    """Render a relative markdown link to the per-stock deep-dive MD."""
    p = row.get("deepdive_path")
    if not p:
        return label
    rel = str(p).replace("\\", "/")
    return f"[{label}]({rel})"


def write_markdown(rows: list[dict], out_path: Path, asof: datetime, failed: list[str]) -> None:
    rows_sorted = sorted(rows, key=lambda r: -r.get("adj_score_geo", 0))

    n_total = len(rows_sorted)
    n_ok = sum(1 for r in rows_sorted if r["tech"])
    n_buy_now = sum(1 for r in rows_sorted if r["tech"] and r["tech"]["buy_action"].startswith("Buy"))
    n_wait = sum(1 for r in rows_sorted if r["tech"] and r["tech"]["buy_action"].startswith("Wait"))
    n_above_200 = sum(1 for r in rows_sorted if r["tech"] and r["tech"]["above_200"])
    n_below_200 = n_ok - n_above_200
    n_trending = sum(1 for r in rows_sorted if r["tech"] and r["tech"]["trend"] == "Trending")
    avg_rsi = sum(r["tech"]["rsi"] for r in rows_sorted if r["tech"]) / max(n_ok, 1)

    lines: list[str] = []
    lines.append("# Next 250 - BUY basket re-ranked with geo overlay + fresh technical levels")
    lines.append("")
    lines.append(f"_Generated: {asof:%Y-%m-%d %H:%M} (yfinance OHLCV asof same day)_  ")
    lines.append(f"_Universe: {n_total} BUY-rated stocks (geo-adjusted)._  ")
    lines.append(f"_Technical OK: **{n_ok}/{n_total}** | Buy-now: **{n_buy_now}** | Wait: **{n_wait}** | Above 200d-SMA: **{n_above_200}/{n_ok}** | Trending fully: **{n_trending}** | Avg RSI: **{avg_rsi:.0f}**_")
    lines.append("")
    lines.append("> **Read order:** sort by *Adj+Geo* (still the primary conviction). The technical columns tell you _how_ to enter, not _whether_. A high-Adj name with a 'Wait' tag is still high conviction - just don't chase it; let it pull back.")
    lines.append("")

    lines.append("## Method")
    lines.append("")
    lines.append("- **Source:** Yahoo Finance daily OHLCV (`TICKER.NS` first, fallback `.BO`).")
    lines.append("- **Stack:** EMA20, SMA50, SMA200, RSI(14), MACD/Signal, ATR(14), 60-day swing high / low.")
    lines.append("- **Buy zone:** if CMP is within +/-5% of EMA20 -> `Buy CMP +/-1-2%`; if >5% above EMA20 -> `Wait` for pullback to EMA20; if below EMA20 but above SMA200 -> `Buy oversold`; if below SMA200 -> `Wait reclaim`.")
    lines.append("- **Stop:** max of (CMP - 2xATR) and (60d swing low x 0.99); if above SMA50, clip to (SMA50 x 0.98); never tighter than 5% below CMP.")
    lines.append("- **Target T1:** if CMP < 60d swing high x 0.97 -> swing high; else CMP + 2xATR.")
    lines.append("- **RR:** (T1 - CMP) / (CMP - Stop).")
    lines.append("- **Tag legend:** `A200/A50/A20` = above all three MAs; `A200/A50` = above 200d & 50d; `A200` = above 200d only; `B200` = below 200d. `MACD+` = MACD line above signal line. `OB`/`OS` = RSI overbought/oversold.")
    lines.append("")

    lines.append("## Re-ranked basket with technical levels")
    lines.append("")
    lines.append("| # | Ticker | Deep-dive | Sector | Adj+Geo | Alloc | CMP | Buy zone | Stop | T1 | RR | Tag |")
    lines.append("|---:|---|---|---|---:|---:|---:|---|---:|---:|---:|---|")
    for i, r in enumerate(rows_sorted, 1):
        ticker = r["ticker"]
        sector = (r.get("sector") or "")[:18]
        adj_geo = r.get("adj_score_geo", 0)
        alloc = r.get("alloc_inr", 0) / 1e5
        link = _md_link("MD", r)
        if not r["tech"]:
            lines.append(f"| {i} | `{ticker}` | {link} | {sector} | {adj_geo:.1f} | Rs.{alloc:.2f}L | - | (no data) | - | - | - | - |")
            continue
        t = r["tech"]
        cmp_s = _fmt_money(t["cmp"])
        stop_s = _fmt_money(t["stop"])
        t1_s = _fmt_money(t["target1"])
        tag = f"{t['ma_tag']} / {t['rsi_tag']} / {t['macd_dir']} / {t['trend']}"
        lines.append(
            f"| {i} | `{ticker}` | {link} | {sector} | {adj_geo:.1f} | Rs.{alloc:.2f}L | "
            f"{cmp_s} | {t['buy_action']} | {stop_s} | {t1_s} | {t['rr']:.1f} | {tag} |"
        )
    lines.append("")

    # Buy-now subset
    buy_now = [r for r in rows_sorted if r["tech"] and r["tech"]["buy_action"].startswith("Buy")]
    if buy_now:
        lines.append(f"## Buy-now subset ({len(buy_now)})")
        lines.append("")
        lines.append("Names where price is in the entry zone right now (no need to wait for a pullback). Sort still by Adj+Geo.")
        lines.append("")
        lines.append("| # | Ticker | Deep-dive | Adj+Geo | Alloc | CMP | Buy | Stop | T1 | RR | Risk %  | Reward % |")
        lines.append("|---:|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|")
        for i, r in enumerate(buy_now, 1):
            t = r["tech"]
            risk_pct = (t["cmp"] - t["stop"]) / t["cmp"] * 100.0
            rew_pct = (t["target1"] - t["cmp"]) / t["cmp"] * 100.0
            lines.append(
                f"| {i} | `{r['ticker']}` | {_md_link('MD', r)} | {r['adj_score_geo']:.1f} | Rs.{r['alloc_inr']/1e5:.2f}L | "
                f"{_fmt_money(t['cmp'])} | {t['buy_action']} | {_fmt_money(t['stop'])} | "
                f"{_fmt_money(t['target1'])} | {t['rr']:.1f} | {risk_pct:.1f}% | {rew_pct:.1f}% |"
            )
        lines.append("")

    # Wait subset
    wait = [r for r in rows_sorted if r["tech"] and r["tech"]["buy_action"].startswith("Wait")]
    if wait:
        lines.append(f"## Wait-for-pullback subset ({len(wait)})")
        lines.append("")
        lines.append("Names where price is extended above EMA20 (>5%) - keep a buy-stop alert at the listed zone instead of chasing.")
        lines.append("")
        lines.append("| # | Ticker | Deep-dive | Adj+Geo | Alloc | CMP | %ext above EMA20 | Wait zone | Stop (if filled) | T1 |")
        lines.append("|---:|---|---|---:|---:|---:|---:|---|---:|---:|")
        for i, r in enumerate(wait, 1):
            t = r["tech"]
            ext = (t["cmp"] - t["ema20"]) / t["ema20"] * 100.0
            lines.append(
                f"| {i} | `{r['ticker']}` | {_md_link('MD', r)} | {r['adj_score_geo']:.1f} | Rs.{r['alloc_inr']/1e5:.2f}L | "
                f"{_fmt_money(t['cmp'])} | {ext:+.1f}% | {t['buy_action']} | "
                f"{_fmt_money(t['stop'])} | {_fmt_money(t['target1'])} |"
            )
        lines.append("")

    # Below 200d
    below = [r for r in rows_sorted if r["tech"] and not r["tech"]["above_200"]]
    if below:
        lines.append(f"## Caution: trading **below 200d-SMA** ({len(below)})")
        lines.append("")
        lines.append("These have BUY fundamentals + geo support but the long-term trend has broken. Wait for a clean reclaim of SMA200 before sizing in.")
        lines.append("")
        lines.append("| Ticker | Deep-dive | Sector | Adj+Geo | CMP | SMA200 | %below | Reclaim trigger |")
        lines.append("|---|---|---|---:|---:|---:|---:|---|")
        for r in below:
            t = r["tech"]
            pct = (t["cmp"] - t["sma200"]) / t["sma200"] * 100.0
            lines.append(
                f"| `{r['ticker']}` | {_md_link('MD', r)} | {(r.get('sector') or '')[:18]} | {r['adj_score_geo']:.1f} | "
                f"{_fmt_money(t['cmp'])} | {_fmt_money(t['sma200'])} | {pct:+.1f}% | "
                f"Daily close above {_fmt_money(t['sma200'])} for 3 sessions |"
            )
        lines.append("")

    # Top RR
    sized = [r for r in rows_sorted if r["tech"]]
    by_rr = sorted(sized, key=lambda r: -r["tech"]["rr"])[:10]
    lines.append("## Top 10 by Risk:Reward (T1 distance / Stop distance)")
    lines.append("")
    lines.append("| Ticker | Deep-dive | Adj+Geo | CMP | Stop | T1 | RR | Risk % | Reward % |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for r in by_rr:
        t = r["tech"]
        risk_pct = (t["cmp"] - t["stop"]) / t["cmp"] * 100.0
        rew_pct = (t["target1"] - t["cmp"]) / t["cmp"] * 100.0
        lines.append(
            f"| `{r['ticker']}` | {_md_link('MD', r)} | {r['adj_score_geo']:.1f} | {_fmt_money(t['cmp'])} | "
            f"{_fmt_money(t['stop'])} | {_fmt_money(t['target1'])} | {t['rr']:.1f} | "
            f"{risk_pct:.1f}% | {rew_pct:.1f}% |"
        )
    lines.append("")

    if failed:
        lines.append("## Failed to fetch / compute")
        lines.append("")
        lines.append(", ".join(f"`{t}`" for t in failed))
        lines.append("")

    lines.append("## Notes")
    lines.append("")
    lines.append("- This is research, **not** financial advice.")
    lines.append("- Levels are derived from the **last close** on Yahoo Finance and recompute every day - re-run this tool before placing an order if the close has moved >2-3%.")
    lines.append("- The *Stop* is a **technical invalidation level**, not a personal risk-budget. Position-size so that (CMP - Stop) x quantity <= 1% of total capital.")
    lines.append("- For F&O entries: lot value already in the geo basket (`contract_value_inr`). Use cash-equivalent quantity (lot size x lots) when applying the stop.")
    lines.append("- This overlay does not replace the per-stock thesis files in `analyses_topmcap/` - those remain the fundamental ground truth.")

    out_path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
