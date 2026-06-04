"""
Resolve a ticker to the best-quality data feed and pull every field the
TradingAgents framework normally collects via tool calls.

Symbol resolution
-----------------
Tries the user-provided ticker first; if its latest valid OHLCV bar is too far
from the requested trade date (or the bar is missing/NaN), tries the explicit
``--fallback`` symbol, then a couple of derived NSE/BSE alternates. The chosen
symbol is the only one used for fundamentals and news so the resulting bundle
stays internally consistent.

Output
------
A per-run directory ``out/<TICKER>_<DATE>/`` containing:
  - ``data_pack.md``   - human-readable rendering
  - ``data_pack.json`` - machine-readable
  - ``manifest.json``  - resolution metadata (requested vs used symbol, dates,
                          fallback reason, file paths)

The Copilot runbook layer reads these files; do not rely on call-order side
effects elsewhere.
"""
from __future__ import annotations

import argparse
import json
import sys
import warnings
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional

warnings.filterwarnings("ignore")

import pandas as pd
import yfinance as yf
from stockstats import wrap as stockstats_wrap

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tradingagents.dataflows.config import set_config  # noqa: E402
from tradingagents.default_config import DEFAULT_CONFIG  # noqa: E402

set_config(DEFAULT_CONFIG)

INDICATORS = [
    "close_50_sma",
    "close_200_sma",
    "close_10_ema",
    "macd",
    "macds",
    "macdh",
    "rsi",
    "boll",
    "boll_ub",
    "boll_lb",
    "atr",
    "vwma",
]

DEFAULT_STALENESS_DAYS = 7  # acceptable gap between requested date and last valid bar


def _safe_history(ticker: str, period: str = "400d") -> pd.DataFrame:
    """Fetch raw OHLCV history. Caller is responsible for staleness validation."""
    try:
        df = yf.Ticker(ticker).history(period=period, auto_adjust=False)
    except Exception:
        return pd.DataFrame()
    if df.empty:
        return df
    # Require Open/High/Low/Close/Volume; rows missing any are unusable.
    needed = ["Open", "High", "Low", "Close", "Volume"]
    df = df.dropna(subset=needed, how="any")
    return df


def _candidates_for(ticker: str, fallback: Optional[str]) -> list[str]:
    """Return the symbol candidates to try, in order. Deduplicates while
    preserving order so each candidate is queried at most once."""
    cands: list[str] = [ticker]
    if fallback and fallback not in cands:
        cands.append(fallback)

    # Auto-derive NSE/BSE counterpart if neither was supplied. yfinance treats
    # ``DSSL.NS`` and ``DSSL.BO`` as separate listings; an Indian ticker often
    # has a clean bar on one exchange and a NaN bar on the other.
    base = ticker.split(".")[0]
    if ticker.endswith(".NS") and f"{base}.BO" not in cands:
        cands.append(f"{base}.BO")
    elif ticker.endswith(".BO") and f"{base}.NS" not in cands:
        cands.append(f"{base}.NS")
    return cands


def resolve_symbol(
    ticker: str,
    trade_date: str,
    fallback: Optional[str],
    staleness_days: int = DEFAULT_STALENESS_DAYS,
) -> tuple[str, pd.DataFrame, dict]:
    """Pick the best symbol/dataframe for the requested trade date.

    A candidate is acceptable if its latest valid OHLCV bar (with all of
    O/H/L/C/V present) is on or before ``trade_date`` and within
    ``staleness_days`` of it. Among acceptable candidates, the one with the
    **freshest** last bar wins (ties broken by candidate order, which preserves
    user preference when both are equally fresh). This avoids the failure
    mode where the user's primary listing has a stale bar (e.g. NSE has a
    NaN row for the requested date) while a fallback listing has a clean bar.
    """
    cutoff = pd.Timestamp(trade_date)
    attempts = []
    acceptable: list[tuple[str, pd.DataFrame, int]] = []  # (symbol, df, staleness)

    for cand in _candidates_for(ticker, fallback):
        df = _safe_history(cand)
        if df.empty:
            attempts.append({"symbol": cand, "reason": "empty history"})
            continue
        df.index = pd.to_datetime(df.index).tz_localize(None)
        usable = df[df.index <= cutoff]
        if usable.empty:
            attempts.append({"symbol": cand, "reason": "no bar at or before trade_date"})
            continue
        last_date = usable.index[-1]
        gap = (cutoff - last_date).days
        if gap > staleness_days:
            attempts.append({
                "symbol": cand,
                "reason": f"latest bar is {gap} days old (>{staleness_days})",
                "last_bar_date": last_date.strftime("%Y-%m-%d"),
            })
            continue
        acceptable.append((cand, usable, gap))
        attempts.append({
            "symbol": cand,
            "reason": "acceptable",
            "last_bar_date": last_date.strftime("%Y-%m-%d"),
            "staleness_days": gap,
        })

    if not acceptable:
        raise RuntimeError(
            f"No usable price data for any of {_candidates_for(ticker, fallback)} "
            f"within {staleness_days} days of {trade_date}. Attempts: {attempts}"
        )

    # Pick the freshest. Python's sort is stable, so equal-freshness ties
    # preserve the original (user-preferred) candidate order.
    best = min(range(len(acceptable)), key=lambda i: acceptable[i][2])
    chosen_symbol, chosen_df, chosen_gap = acceptable[best]
    reason = (
        f"freshest acceptable candidate ({chosen_gap}d stale)"
        if len(acceptable) > 1
        else "only acceptable candidate"
    )
    return chosen_symbol, chosen_df, {"attempts": attempts, "selected_reason": reason}


def fmt_inr(x):
    if x is None or (isinstance(x, float) and (x != x)):
        return "n/a"
    if isinstance(x, (int, float)):
        if abs(x) >= 1e7:
            return f"INR {x/1e7:,.2f} Cr"
        if abs(x) >= 1e5:
            return f"INR {x/1e5:,.2f} L"
        return f"INR {x:,.2f}"
    return str(x)


def _fetch_news(symbol: str) -> list[dict]:
    items = []
    try:
        raw = yf.Ticker(symbol).news or []
        for item in raw[:15]:
            content = item.get("content") or item
            provider = content.get("provider")
            canon = content.get("canonicalUrl")
            items.append({
                "title": content.get("title"),
                "publisher": provider.get("displayName") if isinstance(provider, dict) else content.get("publisher"),
                "pub_date": content.get("pubDate") or content.get("providerPublishTime"),
                "summary": content.get("summary"),
                "url": canon.get("url") if isinstance(canon, dict) else content.get("link"),
            })
    except Exception as e:
        items = [{"error": str(e)}]
    return items


def _compute_indicators(df: pd.DataFrame) -> dict:
    out = {}
    try:
        df_for = df.reset_index().rename(columns={"index": "Date"})
        df_for.columns = [
            c.lower() if c in ("Open", "High", "Low", "Close", "Volume") else c
            for c in df_for.columns
        ]
        ss = stockstats_wrap(df_for)
        for ind in INDICATORS:
            try:
                ss[ind]
                v = ss[ind].iloc[-1]
                out[ind] = round(float(v), 4) if pd.notna(v) else None
            except Exception as e:
                out[ind] = f"error: {e}"
    except Exception as e:
        for ind in INDICATORS:
            out[ind] = f"error: {e}"
    return out


def collect(
    ticker: str,
    trade_date: str,
    fallback: Optional[str],
    out_dir: Path,
    staleness_days: int = DEFAULT_STALENESS_DAYS,
) -> dict:
    """Run the full collection. Returns the manifest dict and writes:
    data_pack.md, data_pack.json, manifest.json under out_dir."""
    out_dir.mkdir(parents=True, exist_ok=True)

    used_symbol, df, resolution = resolve_symbol(ticker, trade_date, fallback, staleness_days)
    last = df.iloc[-1]
    last_date = df.index[-1].strftime("%Y-%m-%d")
    requested_date = pd.Timestamp(trade_date).strftime("%Y-%m-%d")

    # Fundamentals + news both keyed off the SELECTED symbol so the bundle
    # stays internally consistent (rubber-duck finding 3).
    info = {}
    try:
        info = yf.Ticker(used_symbol).info or {}
    except Exception:
        info = {}

    news = _fetch_news(used_symbol)
    indicator_values = _compute_indicators(df)

    closes = df["Close"]
    returns = closes.pct_change().dropna()
    summary = {
        "symbol": used_symbol,
        "as_of": last_date,
        "last_close": float(last["Close"]),
        "last_open": float(last["Open"]),
        "last_high": float(last["High"]),
        "last_low": float(last["Low"]),
        "last_volume": int(last["Volume"]),
        "ret_1d": float(closes.pct_change().iloc[-1]) if len(closes) > 1 else None,
        "ret_5d": float(closes.pct_change(5).iloc[-1]) if len(closes) > 5 else None,
        "ret_20d": float(closes.pct_change(20).iloc[-1]) if len(closes) > 20 else None,
        "ret_60d": float(closes.pct_change(60).iloc[-1]) if len(closes) > 60 else None,
        "vol_20d_annualised": float(returns.tail(20).std() * (252 ** 0.5)) if len(returns) >= 20 else None,
        "high_252d": float(closes.tail(252).max()),
        "low_252d": float(closes.tail(252).min()),
    }

    fundamentals_keys = [
        "longName", "sector", "industry", "marketCap", "trailingPE", "forwardPE",
        "priceToBook", "priceToSalesTrailing12Months", "trailingEps", "forwardEps",
        "dividendYield", "returnOnEquity", "returnOnAssets", "profitMargins",
        "operatingMargins", "grossMargins", "revenueGrowth", "earningsGrowth",
        "totalRevenue", "totalDebt", "totalCash", "debtToEquity", "currentRatio",
        "quickRatio", "freeCashflow", "operatingCashflow", "ebitda", "bookValue",
        "fiftyTwoWeekHigh", "fiftyTwoWeekLow", "fiftyDayAverage", "twoHundredDayAverage",
        "averageVolume", "averageVolume10days", "sharesOutstanding", "floatShares",
        "heldPercentInsiders", "heldPercentInstitutions", "shortRatio",
        "beta", "currency", "exchange", "country", "website", "longBusinessSummary",
    ]
    fundamentals = {k: info.get(k) for k in fundamentals_keys}

    payload = {
        "summary": summary,
        "fundamentals": fundamentals,
        "indicators": indicator_values,
        "news": news,
        "recent_bars": [
            {
                "date": d.strftime("%Y-%m-%d"),
                "open": float(r["Open"]),
                "high": float(r["High"]),
                "low": float(r["Low"]),
                "close": float(r["Close"]),
                "volume": int(r["Volume"]),
            }
            for d, r in df.tail(60).iterrows()
        ],
    }

    json_path = out_dir / "data_pack.json"
    json_path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    md_path = out_dir / "data_pack.md"
    md_path.write_text(_render_data_pack_md(used_symbol, ticker, requested_date, last_date,
                                            summary, fundamentals, fundamentals_keys,
                                            indicator_values, df, news, resolution),
                       encoding="utf-8")

    manifest = {
        "ticker_requested": ticker,
        "ticker_used": used_symbol,
        "fallback_arg": fallback,
        "trade_date_requested": requested_date,
        "actual_data_date": last_date,
        "staleness_days_threshold": staleness_days,
        "data_age_days": (pd.Timestamp(trade_date) - df.index[-1]).days,
        "candidates_tried": resolution["attempts"],
        "selected_reason": resolution["selected_reason"],
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": {
            "data_pack_md": str(md_path.name),
            "data_pack_json": str(json_path.name),
        },
    }
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, default=str), encoding="utf-8"
    )

    print(f"[collect] used_symbol={used_symbol}  data_date={last_date}  "
          f"requested={requested_date}  out_dir={out_dir}")
    return manifest


def _render_data_pack_md(used_symbol, requested_symbol, requested_date, last_date,
                         summary, fundamentals, fundamentals_keys, indicator_values,
                         df, news, resolution) -> str:
    md = []
    md.append(f"# Data pack - {fundamentals.get('longName') or used_symbol} ({used_symbol})")
    md.append(f"_Requested: {requested_symbol} on {requested_date} - "
              f"resolved to: {used_symbol} bar dated {last_date}_\n")

    if requested_symbol != used_symbol or requested_date != last_date:
        md.append("> :warning: **Symbol/date adjustment.** "
                  f"Requested `{requested_symbol}` on `{requested_date}`; "
                  f"using `{used_symbol}` data dated `{last_date}` "
                  f"({resolution['selected_reason']}). "
                  "See `manifest.json` for the full attempt log.\n")

    md.append("## Price summary")
    md.append(f"- **Last close:** {fmt_inr(summary['last_close'])}")
    md.append(f"- **OHLC (latest bar):** O {fmt_inr(summary['last_open'])} / H "
              f"{fmt_inr(summary['last_high'])} / L {fmt_inr(summary['last_low'])} / "
              f"C {fmt_inr(summary['last_close'])}")
    md.append(f"- **Volume (latest):** {summary['last_volume']:,}")

    def pct(x): return f"{x*100:+.2f}%" if x is not None else "n/a"
    md.append(f"- **1d / 5d / 20d / 60d return:** {pct(summary['ret_1d'])} / "
              f"{pct(summary['ret_5d'])} / {pct(summary['ret_20d'])} / {pct(summary['ret_60d'])}")
    if summary["vol_20d_annualised"] is not None:
        md.append(f"- **20d annualised vol:** {summary['vol_20d_annualised']*100:.1f}%")
    md.append(f"- **52w high / low (sample window):** {fmt_inr(summary['high_252d'])} / "
              f"{fmt_inr(summary['low_252d'])}\n")

    md.append("## Fundamentals (yfinance .info snapshot)")
    md.append("> Some yfinance .info fields are known to be stale on Indian small-caps "
              "(notably `dividendYield`). Treat outliers with skepticism.\n")
    for k in fundamentals_keys:
        v = fundamentals.get(k)
        if v is None or v == "":
            continue
        if k == "longBusinessSummary":
            md.append(f"\n**Business summary:** {v}\n")
        elif k in ("marketCap", "totalRevenue", "totalDebt", "totalCash",
                   "freeCashflow", "operatingCashflow", "ebitda"):
            md.append(f"- **{k}:** {fmt_inr(v)}")
        elif isinstance(v, float) and abs(v) < 5 and k.endswith(("Yield", "Margins", "Growth", "Equity", "Assets")):
            md.append(f"- **{k}:** {v*100:.2f}%")
        else:
            md.append(f"- **{k}:** {v}")
    md.append("")

    md.append("## Technical indicators (latest values)")
    md.append("| Indicator | Latest value |")
    md.append("| --- | --- |")
    for k, v in indicator_values.items():
        md.append(f"| {k} | {v if v is not None else 'n/a'} |")
    md.append("")

    md.append("## Last 30 trading bars")
    md.append("| Date | Open | High | Low | Close | Volume |")
    md.append("| --- | --- | --- | --- | --- | --- |")
    for d, r in df.tail(30).iterrows():
        md.append(f"| {d.strftime('%Y-%m-%d')} | {r['Open']:.2f} | {r['High']:.2f} | "
                  f"{r['Low']:.2f} | {r['Close']:.2f} | {int(r['Volume']):,} |")
    md.append("")

    md.append("## Recent news (yfinance feed)")
    if not news or all(not n.get("title") for n in news):
        md.append("> :warning: **No news items returned by yfinance for this ticker.** "
                  "The News Analyst MUST acknowledge this gap and either (a) reason about "
                  "what kind of catalyst is implied by the price/volume signature, or "
                  "(b) explicitly defer to the user to supply news.\n")
    else:
        for n in news:
            if n.get("error"):
                md.append(f"- _error fetching news: {n['error']}_")
                continue
            t = n.get("title") or "(untitled)"
            pub = n.get("publisher") or "?"
            d = n.get("pub_date") or ""
            md.append(f"- **{t}** - {pub} ({d})")
            if n.get("summary"):
                md.append(f"  > {n['summary']}")
            if n.get("url"):
                md.append(f"  [link]({n['url']})")
        md.append("")

    md.append("## Resolution log (from manifest.json)")
    md.append(f"- **selected reason:** {resolution['selected_reason']}")
    if resolution["attempts"]:
        md.append("- **rejected candidates:**")
        for a in resolution["attempts"]:
            md.append(f"  - `{a['symbol']}`: {a['reason']}")
    md.append("")

    return "\n".join(md)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ticker", required=True)
    p.add_argument("--fallback", default=None,
                   help="Optional explicit fallback ticker (e.g. DSSL.BO when --ticker DSSL.NS).")
    p.add_argument("--date", required=True, help="Trade date YYYY-MM-DD.")
    p.add_argument("--out", default=None,
                   help="Output directory. Defaults to copilot_runner/out/<TICKER>_<DATE>/.")
    p.add_argument("--staleness-days", type=int, default=DEFAULT_STALENESS_DAYS)
    a = p.parse_args()

    if a.out is None:
        safe = a.ticker.replace(".", "_").replace("/", "_")
        out_dir = Path(__file__).resolve().parent / "out" / f"{safe}_{a.date}"
    else:
        out_dir = Path(a.out)

    collect(a.ticker, a.date, a.fallback, out_dir, a.staleness_days)


if __name__ == "__main__":
    main()
