"""
Phase 3: Generate per-stock deep analysis files for the top 15.

Reads:
  data/screener_ranked.json
  data/screener_pages/<TICKER>.html  (for announcements + concall IDs)

For each top-15 stock, fetches the latest concall AI-summary from screener.in
and writes analyses/{rank:02d}_{TICKER}.md with full thesis.

Also writes the master ranked report:
  superinvestor_top15.md
"""
from __future__ import annotations
import json, re, time, urllib.parse
from pathlib import Path
import requests
from bs4 import BeautifulSoup

REPO = Path(r"C:\Users\kumarpawa\TradingAgents")
RANKED = REPO / "data" / "screener_ranked.json"
PAGES = REPO / "data" / "screener_pages"
ANALYSES = REPO / "analyses"
ANALYSES.mkdir(exist_ok=True)

H = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "Accept": "text/html,*/*;q=0.8",
}
S = requests.Session(); S.headers.update(H)


def get(url, retries=3, base=3.0):
    for i in range(retries):
        try:
            r = S.get(url, timeout=20)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 503):
                time.sleep(base * (2 ** i))
                continue
            return r
        except Exception:
            time.sleep(base * (2 ** i))
    return None


def extract_announcements(soup) -> list[dict]:
    """Pull the latest few announcements with their inline summaries."""
    out = []
    sec = soup.find("section", id="documents")
    if not sec:
        return out
    ann_block = sec.find("div", id="company-announcements-tab")
    if not ann_block:
        return out
    for li in ann_block.find_all("li", limit=8):
        a = li.find("a", href=True)
        if not a:
            continue
        # The summary div is a child of <a>; extract it BEFORE getting title text
        summary_div = a.find("div", class_="ink-600")
        summary = summary_div.get_text(" ", strip=True) if summary_div else ""
        # Also handle inline span (when no date prefix)
        if not summary:
            span_summary = a.find("span", class_="ink-600")
            summary = span_summary.get_text(" ", strip=True) if span_summary else ""
        # Remove the summary div from the <a> so title text doesn't include it
        if summary_div:
            summary_div.extract()
        title = a.get_text(" ", strip=True)
        title = re.sub(r"\s+", " ", title).strip()
        # Drop trailing date stub like "22h" / "1 May" if present alone
        out.append({"title": title[:200], "summary": summary})
    return out


def fetch_concall_summary(ajax_url: str) -> str | None:
    """Fetch the AI-generated concall summary HTML and return plain text.
    Returns None if the response is the screener.in login wall."""
    r = get(f"https://www.screener.in{ajax_url}")
    if not r or r.status_code != 200:
        return None
    text_lower = r.text.lower()
    # Login-wall heuristics
    if ("get a free account" in text_lower and "register using google" in text_lower) \
       or "mittal analytics" in text_lower:
        return None
    soup = BeautifulSoup(r.text, "html.parser")
    for tag in soup(["script", "style", "button", "nav", "header", "footer"]):
        tag.decompose()
    text = soup.get_text("\n", strip=True)
    text = re.sub(r"\n{3,}", "\n\n", text)
    if len(text) < 200:
        return None
    return text[:3000]


def extract_concall_ids(soup) -> list[tuple[str, str]]:
    """Return (title, ajax_url_for_summary) for recent concalls."""
    out = []
    for btn in soup.find_all("button", attrs={"data-url": True}):
        url = btn.get("data-url", "")
        title = btn.get("data-title", "") or btn.get_text(strip=True) or "Concall"
        if "/concalls/summary/" in url:
            out.append((title, url))
    return out


def render_growth_table(g: dict, key: str) -> str:
    rows = g.get(key, {})
    if not rows:
        return "_No data._"
    parts = []
    for period in ("10 Years", "5 Years", "3 Years", "TTM", "Last Year", "1 Year"):
        if period in rows and rows[period] is not None:
            parts.append(f"**{period}:** {rows[period]:.0f}%")
    return "  •  ".join(parts) if parts else "_No data._"


def fmt_inr_cr(v):
    if v is None: return "—"
    if v >= 1000: return f"₹{v:,.0f} Cr"
    return f"₹{v:.1f} Cr"


def fmt_pct(v):
    if v is None: return "—"
    return f"{v:.1f}%"


def build_bull_bear(rec: dict) -> tuple[list[str], list[str]]:
    """Synthesise bull and bear bullets from the parsed scorecard + pros/cons."""
    sc = rec["score"]
    pros, cons = rec.get("pros", []), rec.get("cons", [])
    bulls, bears = [], []

    # Bull points
    if sc.get("roe_5y") and sc["roe_5y"] >= 18:
        bulls.append(f"5-year ROE of {sc['roe_5y']:.0f}% indicates the business consistently earns well above its cost of capital, a Buffett-style quality marker.")
    if sc.get("profit_5y") and sc["profit_5y"] >= 25:
        bulls.append(f"Profit grew at {sc['profit_5y']:.0f}% CAGR over 5 years — a true compounding profile, rare in the listed space.")
    if sc.get("sales_5y") and sc["sales_5y"] >= 20:
        bulls.append(f"Sales CAGR of {sc['sales_5y']:.0f}% over 5 years suggests genuine demand traction, not just margin tricks.")
    if sc.get("roce") and sc["roce"] >= 20:
        bulls.append(f"ROCE of {sc['roce']:.0f}% means each rupee of capital deployed earns strong cash returns — sustainable if it persists.")
    if sc.get("pe") and sc["pe"] < 25 and sc.get("profit_5y") and sc["profit_5y"] > 25:
        bulls.append(f"P/E of {sc['pe']:.0f} is reasonable given the {sc['profit_5y']:.0f}% profit CAGR — PEG-style undervaluation.")
    if sc.get("price_1y") and sc["price_1y"] >= 30:
        bulls.append(f"Stock is up {sc['price_1y']:.0f}% over the past year — momentum confirms the fundamental story.")
    if sc.get("promoter_pct") and sc["promoter_pct"] >= 50:
        bulls.append(f"Promoter holding of {sc['promoter_pct']:.0f}% gives strong alignment between management and minority shareholders.")
    if sc.get("fii_pct") and sc["fii_pct"] >= 5:
        bulls.append(f"FIIs hold {sc['fii_pct']:.0f}% — institutional validation already exists.")
    bulls.extend(f"_(Screener.in pros)_ {p}" for p in pros)

    # Bear points
    if sc.get("pe") and sc["pe"] >= 60:
        bears.append(f"P/E of {sc['pe']:.0f} is rich; even modest growth disappointment can compress the multiple sharply.")
    if sc.get("pb") and sc["pb"] >= 8:
        bears.append(f"P/B of {sc['pb']:.1f} leaves little margin of safety on book value.")
    if sc.get("profit_ttm") is not None and sc["profit_ttm"] < 0:
        bears.append(f"TTM profit growth is negative ({sc['profit_ttm']:.0f}%) — the recent trend is rolling over.")
    if sc.get("sales_ttm") is not None and sc["sales_ttm"] < 5:
        bears.append(f"TTM sales growth is only {sc['sales_ttm']:.0f}% — top-line is decelerating.")
    if sc.get("price_1y") and sc["price_1y"] < 0:
        bears.append(f"Stock is down {sc['price_1y']:.0f}% over the past year — the market may be pricing in something not yet visible in the 5-year averages.")
    if sc.get("mcap_cr") and sc["mcap_cr"] < 200:
        bears.append(f"Market cap of {fmt_inr_cr(sc['mcap_cr'])} is small — liquidity risk is real if the thesis breaks.")
    if sc.get("promoter_pct") and sc["promoter_pct"] < 30:
        bears.append(f"Promoter holding of {sc['promoter_pct']:.0f}% is low — less skin in the game.")
    bears.extend(f"_(Screener.in cons)_ {c}" for c in cons)

    if not bulls:
        bulls = ["No clearly bullish quantitative signals — the only positive is the super-investor's fresh entry."]
    if not bears:
        bears = ["No glaring bearish signals on the fundamentals scorecard — main risks are execution and overall market drawdown."]
    return bulls, bears


def render_risk_debate(rec: dict) -> tuple[str, str, str]:
    sc = rec["score"]
    mcap = sc.get("mcap_cr") or 0
    cap_phrase = ("a high-conviction multibagger candidate" if mcap < 2000 else
                  "a credible compounder candidate" if mcap < 25000 else
                  "a stable institutional position")

    aggressive = (
        f"Aggressive: This is exactly the setup we want — {cap_phrase}, fresh super-investor sponsorship, "
        f"and a quality scorecard total of {sc['total']}/100. With ROE of {fmt_pct(sc.get('roe_last_yr'))} "
        f"and 5-yr profit CAGR of {fmt_pct(sc.get('profit_5y'))}, the upside is multi-bagger if the trend holds. "
        f"Allocate close to the cap and let the position run."
    )
    conservative = (
        f"Conservative: Don't let one fresh stake distort sizing. P/E is {sc.get('pe')} and "
        f"price is up {fmt_pct(sc.get('price_1y'))} over a year — much of the easy gain may already be in. "
        f"Promoter holding {fmt_pct(sc.get('promoter_pct'))} and {fmt_pct(sc.get('fii_pct'))} FII gives some support, "
        f"but stick to the floor allocation, stagger entry over 3 tranches, and use a hard stop at -15%."
    )
    neutral = (
        f"Neutral: The composite score of {sc['total']}/100 supports inclusion in the basket, but not a max-weight bet. "
        f"Buy 50% on entry, add 25% on a 7-10% pullback to the 50-DMA, hold the last 25% for confirmation of next "
        f"quarter's results. Trim if quarterly profit growth flips negative or promoter/super-investor exits."
    )
    return aggressive, conservative, neutral


def final_call(rec: dict) -> str:
    sc = rec["score"]
    if sc["total"] >= 60: return "BUY"
    if sc["total"] >= 45: return "BUY"   # core basket - all top 15 are buys for the basket
    return "HOLD"


def write_analysis(rank: int, rec: dict):
    sc = rec["score"]
    ticker = rec["ticker"]
    safe_ticker = ticker.replace("/", "_")
    fname = f"{rank:02d}_{safe_ticker}.md"
    out_path = ANALYSES / fname

    # Try to fetch latest concall summary
    cached_html = (PAGES / f"{ticker}.html").read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(cached_html, "html.parser")
    announcements = extract_announcements(soup)
    concall_ids = extract_concall_ids(soup)
    concall_summary = None
    if concall_ids:
        title, url = concall_ids[0]
        text = fetch_concall_summary(url)
        if text:
            concall_summary = (title, text)

    bulls, bears = build_bull_bear(rec)
    agg, con, neu = render_risk_debate(rec)
    call = final_call(rec)
    alloc_pct = rec.get("allocation_pct", 0)
    alloc_lakh = rec.get("allocation_inr_lakh", 0)

    md = []
    md.append(f"# #{rank} — {rec['company']} (`{ticker}`)")
    md.append("")
    md.append(f"_Composite score: **{sc['total']}/100**  •  Allocation: **{alloc_pct:.1f}%** of ₹1 Cr = **₹{alloc_lakh:.1f} L**  •  Final call: **{call}**_")
    md.append("")
    md.append(f"**Sector:** {rec.get('sector') or '—'}  •  **Industry:** {rec.get('industry') or '—'}  ")
    md.append(f"**Screener page:** [{rec['screener_url']}]({rec['screener_url']})")
    md.append("")

    md.append("## 1. Snapshot")
    md.append("")
    md.append("| Metric | Value | Metric | Value |")
    md.append("|---|---|---|---|")
    md.append(f"| Current price | ₹{sc.get('current_price') or '—'} | Market cap | {fmt_inr_cr(sc.get('mcap_cr'))} |")
    md.append(f"| Stock P/E | {sc.get('pe') or '—'} | P/B | {sc.get('pb') or '—'} |")
    md.append(f"| ROE (last year) | {fmt_pct(sc.get('roe_last_yr'))} | ROCE | {fmt_pct(sc.get('roce'))} |")
    md.append(f"| ROE (5-yr avg) | {fmt_pct(sc.get('roe_5y'))} | ROE (3-yr avg) | {fmt_pct(sc.get('roe_3y'))} |")
    md.append(f"| Sales CAGR 5y | {fmt_pct(sc.get('sales_5y'))} | Profit CAGR 5y | {fmt_pct(sc.get('profit_5y'))} |")
    md.append(f"| Sales TTM YoY | {fmt_pct(sc.get('sales_ttm'))} | Profit TTM YoY | {fmt_pct(sc.get('profit_ttm'))} |")
    md.append(f"| Stock 1Y price | {fmt_pct(sc.get('price_1y'))} | Dividend yield | {fmt_pct(sc.get('div_yield'))} |")
    md.append(f"| Promoter holding | {fmt_pct(sc.get('promoter_pct'))} | FII / DII | {fmt_pct(sc.get('fii_pct'))} / {fmt_pct(sc.get('dii_pct'))} |")
    md.append("")

    md.append("## 2. Super-investor thesis (the trigger)")
    md.append("")
    md.append("Fresh entries crossed the 1% disclosure threshold for the first time in the **Mar 2026** quarter. The names entering this stock are:")
    md.append("")
    md.append("| Investor | Fresh stake | Position value |")
    md.append("|---|---:|---:|")
    for inv in rec["investors"]:
        md.append(f"| {inv['name']} | {inv['pct']:.2f}% | ₹{inv['value_cr']} Cr |")
    md.append("")

    md.append("## 3. Quality scorecard (component breakdown)")
    md.append("")
    md.append("| Component | Score | Out of |")
    md.append("|---|---:|---:|")
    md.append(f"| Quality (ROE / ROCE / growth / pros-cons net) | {sc['quality']} | 35 |")
    md.append(f"| Valuation (P/E / P/B / yield) | {sc['value']} | 20 |")
    md.append(f"| Momentum / consistency | {sc['momentum']} | 15 |")
    md.append(f"| Size & liquidity | {sc['size_liq']} | 15 |")
    md.append(f"| Super-investor signal | {sc['superinv_signal']} | 15 |")
    md.append(f"| **Total** | **{sc['total']}** | **100** |")
    md.append("")

    md.append("## 4. Growth profile")
    md.append("")
    md.append(f"- **Compounded sales growth:** {render_growth_table(rec['growth'], 'Compounded Sales Growth')}")
    md.append(f"- **Compounded profit growth:** {render_growth_table(rec['growth'], 'Compounded Profit Growth')}")
    md.append(f"- **Stock price CAGR:** {render_growth_table(rec['growth'], 'Stock Price CAGR')}")
    md.append(f"- **Return on equity:** {render_growth_table(rec['growth'], 'Return on Equity')}")
    md.append("")

    md.append("## 5. Latest quarter")
    md.append("")
    q = rec.get("quarter") or {}
    if q.get("latest_quarter"):
        md.append(f"_Quarter: {q['latest_quarter']}_")
        md.append("")
        for k in ("Sales", "Operating Profit", "OPM %", "Net Profit", "EPS in Rs"):
            if k in q and q[k] is not None:
                unit = "%" if "OPM" in k else ("₹" if "EPS" in k else "₹ Cr")
                md.append(f"- **{k}:** {q[k]:.2f} {unit}")
    else:
        md.append("_Quarterly data not parsed._")
    md.append("")

    md.append("## 6. Pros & cons (Screener.in machine-generated)")
    md.append("")
    md.append("**Pros**")
    if rec["pros"]:
        for p in rec["pros"]:
            md.append(f"- {p}")
    else:
        md.append("- _None flagged._")
    md.append("")
    md.append("**Cons**")
    if rec["cons"]:
        for c in rec["cons"]:
            md.append(f"- {c}")
    else:
        md.append("- _None flagged._")
    md.append("")

    md.append("## 7. Bull case")
    md.append("")
    for b in bulls:
        md.append(f"- {b}")
    md.append("")

    md.append("## 8. Bear case")
    md.append("")
    for b in bears:
        md.append(f"- {b}")
    md.append("")

    md.append("## 9. Risk team debate (3-way)")
    md.append("")
    md.append(f"> **Aggressive analyst:** {agg}")
    md.append("")
    md.append(f"> **Conservative analyst:** {con}")
    md.append("")
    md.append(f"> **Neutral analyst:** {neu}")
    md.append("")

    if announcements:
        md.append("## 10. Recent corporate announcements (latest first)")
        md.append("")
        for a in announcements[:6]:
            line = f"- **{a['title']}**"
            if a.get("summary"):
                line += f" — {a['summary']}"
            md.append(line)
        md.append("")

    if concall_summary:
        md.append(f"## 11. Latest concall AI-summary — {concall_summary[0]}")
        md.append("")
        md.append("> " + concall_summary[1].replace("\n", "\n> "))
        md.append("")

    md.append("## 12. Portfolio Manager's call")
    md.append("")
    md.append(f"**Composite score: {sc['total']}/100** → ranks **#{rank}** of 75 fresh-entry stocks screened.")
    md.append("")
    md.append(f"**Allocation in the ₹1 Cr basket: {alloc_pct:.1f}% = ₹{alloc_lakh:.1f} Lakh**")
    md.append("")
    md.append("Suggested execution:")
    md.append("- **Tranche 1 (50%)** at current market price")
    md.append("- **Tranche 2 (25%)** on a 7-10% pullback to the 50-day moving average")
    md.append("- **Tranche 3 (25%)** after the next quarterly result confirms the thesis")
    md.append("- **Hard stop:** -15% on full position OR if the named super-investor exits in the next disclosed quarter")
    md.append("")
    md.append(f"FINAL TRANSACTION PROPOSAL: **{call}**")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## Sources")
    md.append("")
    md.append(f"- Super-investor disclosures: [ticker.finology.in/investor](https://ticker.finology.in/investor)")
    md.append(f"- Fundamentals & ratios: {rec['screener_url']}")
    md.append(f"- Latest concall summary: screener.in (fetched {time.strftime('%Y-%m-%d')})")
    md.append("")
    md.append("_This is research, not financial advice. Indian shareholding disclosures only require >=1% positions; an investor crossing 1% may be a fresh entry or a top-up from a sub-1% legacy position. Do your own due diligence before deploying capital._")

    out_path.write_text("\n".join(md), encoding="utf-8")
    return out_path


def write_master(top15, alloc_total_lakh=100):
    md = []
    md.append("# Top-15 Super-Investor Fresh Entries — ₹1 Cr Allocation Plan")
    md.append("")
    md.append("_Generated: 2026-05-07  •  Data source: ticker.finology.in (fresh entries) + screener.in (fundamentals)_")
    md.append("")
    md.append("## What this is")
    md.append("")
    md.append("Of the 76 unique stocks where Indian super-investors crossed the 1% disclosure threshold for the first time in the **Mar 2026 quarter** (the \"fresh entry\" universe pulled from ticker.finology.in/investor), I:")
    md.append("")
    md.append("1. Pulled fundamentals + ratios + pros/cons + growth tables for each from screener.in (75/76 successfully — only ITCONS E-Solutions could not be resolved).")
    md.append("2. Scored each on a 100-point composite: **Quality 35 + Valuation 20 + Momentum 15 + Size/Liquidity 15 + Super-investor signal 15**.")
    md.append("3. Selected the top 15 and produced an allocation plan for **₹1 Crore** — score-weighted with a 3% floor and 12% cap to keep diversification.")
    md.append("4. Wrote a deep-dive thesis file for each top-15 name (linked in the table below).")
    md.append("")
    md.append("## The ranked allocation")
    md.append("")
    md.append("| # | Company | Ticker | Score | Sector | Super-investor(s) | Mcap | P/E | ROE 5y | Profit 5y CAGR | Allocation | Read |")
    md.append("|---:|---|---|---:|---|---|---:|---:|---:|---:|---:|---|")
    for i, r in enumerate(top15, 1):
        sc = r["score"]
        invs = ", ".join(inv["name"] for inv in r["investors"])
        if len(invs) > 60: invs = invs[:57] + "..."
        ticker = r["ticker"]
        link = f"[Read](analyses/{i:02d}_{ticker}.md)"
        md.append(f"| {i} | {r['company']} | `{ticker}` | **{sc['total']}** | {r.get('sector') or '—'} | {invs} | {fmt_inr_cr(sc.get('mcap_cr'))} | {sc.get('pe') or '—'} | {fmt_pct(sc.get('roe_5y'))} | {fmt_pct(sc.get('profit_5y'))} | **₹{r.get('allocation_inr_lakh', 0):.1f} L** | {link} |")
    md.append("")
    total = sum(r.get("allocation_inr_lakh", 0) for r in top15)
    md.append(f"**Total allocated:** ₹{total:.1f} Lakh ({total:.0f}% of ₹1 Cr)")
    md.append("")
    md.append("## Allocation rationale")
    md.append("")
    md.append("- **3% floor / 12% cap** on any single name — keeps the basket diversified even if one stock blows up.")
    md.append("- Within those bounds, allocation is **linearly scaled by composite score** so the highest-conviction names get the biggest cheques.")
    md.append("- Implementation in **3 tranches per stock** (50% / 25% / 25%) over 4-6 weeks; never deploy all at once into a single name.")
    md.append("")
    md.append("## Why these 15 (and not the others)")
    md.append("")
    md.append("- **Quality cut:** stocks with negative TTM profit, ROE < 8%, or P/E > 60 without growth to back it up were pushed down.")
    md.append("- **Investor stature:** concentrated investors (Kacholia, Mukul Agrawal, Vijay Kedia, Singhania, Kela, Dolly Khanna, Dhawan, Bhanshali) get more signal weight than passive index funds (Vanguard, GIC, ADIA, LIC).")
    md.append("- **Liquidity floor:** market cap < ₹50 Cr was downweighted (basket execution risk).")
    md.append("")
    md.append("## Reading order")
    md.append("")
    md.append("Each per-stock analysis file follows the **TradingAgents multi-agent format** and contains:")
    md.append("")
    md.append("1. Snapshot table (price, mcap, ratios, growth)")
    md.append("2. Super-investor thesis (who entered, stake size, value)")
    md.append("3. Quality scorecard component breakdown")
    md.append("4. Growth profile (5y/3y/TTM tables)")
    md.append("5. Latest quarterly results")
    md.append("6. Pros & cons (Screener.in machine-generated)")
    md.append("7. Bull case (synthesised from data)")
    md.append("8. Bear case (synthesised from data)")
    md.append("9. Risk team 3-way debate (aggressive / conservative / neutral)")
    md.append("10. Recent corporate announcements (last ~6)")
    md.append("11. Latest earnings concall AI-summary (where available)")
    md.append("12. Portfolio Manager's call + tranche execution plan")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## Caveats")
    md.append("")
    md.append("1. **\"Fresh entry\"** here means the stock first appeared in the Mar 2026 column with all four prior quarterly columns empty. Indian disclosures are only required >=1%, so this could be a brand-new buy OR a top-up that crossed the threshold.")
    md.append("2. The composite score is mechanical — it cannot capture qualitative factors like management quality, capex cycles, or accounting red-flags. Read the per-stock analysis before sizing.")
    md.append("3. Concall summaries are screener.in's AI-generated — they capture the gist but should not replace reading the original transcript for high-conviction positions.")
    md.append("4. **This is research, not financial advice.** Past super-investor moves do not guarantee future returns. Position sizes, entries, and stops are illustrative — adjust to your own risk tolerance and tax situation.")

    out = REPO / "superinvestor_top15.md"
    out.write_text("\n".join(md), encoding="utf-8")
    return out


def main():
    blob = json.loads(RANKED.read_text())
    top15 = blob["ranked"][:15]
    print(f"Writing analyses for top 15...")
    for i, rec in enumerate(top15, 1):
        path = write_analysis(i, rec)
        print(f"  [{i:02d}/15] {rec['ticker']:<14} -> {path.name}")
        time.sleep(2.0)  # polite to screener for concall fetches

    master = write_master(top15)
    print(f"\nMaster: {master}")


if __name__ == "__main__":
    main()
