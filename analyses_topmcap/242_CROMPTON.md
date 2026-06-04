# 242. Crompton Greaves Consumer Electricals Ltd. (`CROMPTON`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#192**  •  Output rank/file id: **242**  •  Composite score: **41.01/100**  •  Final call: **SELL**  •  F&O eligible_

**Sector:** Consumer Durables  •  **Industry:** Household Appliances
**Local sources:** `data/screener_pages/CROMPTON.html` and `data/docs/CROMPTON/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹285 | Market cap | ₹18,326 Cr |
| Stock P/E | 54.6 | P/B (calc.) | 6.18× |
| Book value | ₹ 46.1 | Dividend yield | 1.05 % |
| ROE | 10.6 % | ROCE | 18.1 % |
| 52w high / low | ₹ 364 / 217 | 52w range position | 46.3% |
| Promoter holding | — | FII / DII | 20.5% / 66.1% |
| F&O lot size | 1800 | 1-lot contract / margin | ₹5.13 Lakh / ₹1.03 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/CROMPTON.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#192** in the local next-250 interleaved batch manifest; market cap is **₹18,326 Cr**.
- **Composite score:** **41.01/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Institutional flow 9.00/9, Balance sheet 7.40/10.
- **Weakest pillars from `score_components`:** Promoter 0.00/9, Valuation 1.55/13.
- **F&O implementation is available:** lot size 1800 for MAY-26; one lot controls ₹5.13 Lakh and needs roughly ₹1.03 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 2.93 | 22 | Major drag on the composite score. |
| Quality | 6.88 | 18 | Weak / mixed; diligence focus. |
| Valuation | 1.55 | 13 | Major drag on the composite score. |
| Balance sheet | 7.40 | 10 | Adequate but needs evidence from latest results. |
| Institutional flow | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Promoter | 0.00 | 9 | Major drag on the composite score. |
| Momentum / consistency | 3.25 | 9 | Weak / mixed; diligence focus. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **41.01** | **100** | **SELL zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** —  •  **5 Years:** 11.0%  •  **3 Years:** 6.0%  •  **TTM:** 3.0%
- **Compounded profit growth:** **10 Years:** —  •  **5 Years:** -11.0%  •  **3 Years:** -10.0%  •  **TTM:** -40.0%
- **Stock price CAGR:** **10 Years:** 8.0%  •  **5 Years:** -5.0%  •  **3 Years:** 4.0%  •  **1 Year:** -14.0%
- **Return on equity:** **10 Years:** —  •  **5 Years:** 17.0%  •  **3 Years:** 14.0%  •  **Last Year:** 11.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **11.0% / -11.0%**, with TTM profit growth at **-40.0%**. This is the core growth evidence behind the **Growth 2.93/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 2,283.00 | 2,061.00 | 10.8% | 1998 → 1916 → 1898 → 2283 |
| Operating / financing profit | 271.00 | 267.00 | 1.5% | 192 → 158 → 195 → 271 |
| Margin % | 12.00 | 13.00 | -7.7% | 10 → 8 → 10 → 12 |
| Net profit | -531.00 | 172.00 | -408.7% | 124 → 75 → 101 → -531 |
| EPS | -8.29 | 2.63 | -415.2% | 1.90 → 1.11 → 1.53 → -8.29 |

Batch latest-quarter snapshot also records: Sales 2283.0, Operating Profit 271.0, OPM % 12.0, Net Profit -531.0, EPS in Rs -8.29.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company has reduced debt.
- Company is almost debt free.

**Cons**
- The company has delivered a poor sales growth of 11.0% over past five years.
- Debtor days have increased from 39.0 to 48.9 days.

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| FIIs | 29.20% | 25.56% | 20.55% | 20.49% | falling |
| DIIs | 58.93% | 61.24% | 65.73% | 66.11% | rising |
| Government | 0.00% | 0.01% | 0.01% | 0.01% | flat / mixed |
| Public | 11.88% | 13.18% | 13.71% | 13.37% | rising |

Latest snapshot: Promoters **—**, FIIs **20.5%**, DIIs **66.1%**, Public **13.4%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Consumer Durables / Household Appliances**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `PGEL` | PG Electroplast Ltd. | Consumer Durables / Consumer Durables | ₹14,159 Cr | 47.72 |
| `AMBER` | Amber Enterprises India Ltd. | Consumer Durables / Consumer Durables | ₹29,200 Cr | 51.31 |
| `BLUESTARCO` | Blue Star Ltd. | Consumer Durables / Consumer Durables | ₹33,521 Cr | 67.28 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **41.01/100** with strongest pillars **F&O tradeability 10.00/10, Institutional flow 9.00/9, Balance sheet 7.40/10** is not enough to offset the weak score; it remains a watchlist-only name.
- Screener quality metrics show **ROCE 18.1 %** and **ROE 10.6 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 11.0% / -11.0%**.
- Cached disclosure evidence includes: “rs Brand on E-com; #2 Air coolers in E-com Pumps Solar Pumps Presence Maharashtra Rajasthan Haryana >4k Resi >3.5k Agri Fans India No.1 Top 3 Resi Pumps Residential Pumps #1 Player Resi Pumps World’s No.1 Ceiling Fan’s Brand >15k Lighting Pre- 2016 *Category in which Company operates Public Expanding Total Addressable Market (TAM): Reinforcing market lead...” — `presentation_May_2026_0394a9f5-8ba4-4090-82ac-31bfb0db197b.txt`.

**Bear case**
- Weakest pillars are **Promoter 0.00/9, Valuation 1.55/13**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: The company has delivered a poor sales growth of 11.0% over past five years.; Debtor days have increased from 39.0 to 48.9 days..
- Valuation is demanding: cached Screener P/E is **54.6** and calculated P/B is **6.18×**.
- Latest parsed net profit is negative (**-531.00**), so this is not a clean compounding setup.

**Neutral synthesis**
- Neutral stance: use the call **SELL** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹285 and range position is 46.3%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **SELL** |
| Entry zone | ₹214–₹285 (only a deep-value/watchlist level; no fresh buy now) |
| Initial sizing in ₹1 Cr basket | **0% fresh allocation** |
| Stop / thesis break | ₹251 or if the weakest pillars (Promoter 0.00/9, Valuation 1.55/13) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹256 |

Execution: no fresh cash allocation. Existing holders should reduce/exit on strength unless the next disclosure cycle repairs the scorecard.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_May_2026_0394a9f5-8ba4-4090-82ac-31bfb0db197b.pdf`
- `presentation_May_2026_0394a9f5-8ba4-4090-82ac-31bfb0db197b.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| fans | “rs Brand on E-com; #2 Air coolers in E-com Pumps Solar Pumps Presence Maharashtra Rajasthan Haryana >4k Resi >3.5k Agri Fans India No.1 Top 3 Resi Pumps Residential Pumps #1 Player Resi Pumps World’s No.1 Ceiling Fan’s Brand >15k Lighting Pre- 2016 *Category in which Company operates Public Expanding Total Addressable Market (TAM): Reinforcing market lead...” | `presentation_May_2026_0394a9f5-8ba4-4090-82ac-31bfb0db197b.txt` |
| fans | “rs Brand on E-com; #2 Air coolers in E-com Pumps Solar Pumps Presence Maharashtra Rajasthan Haryana >4k Resi >3.5k Agri Fans India No.1 Top 3 Resi Pumps Residential Pumps #1 Player Resi Pumps World’s No.1 Ceiling Fan’s Brand >15k Lighting Pre- 2016 *Category in which Company operates Public Expanding Total Addressable Market (TAM): Reinforcing market lead...” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 683, 479, 199; Reserves: 2871, 3261, 2838; Total Liabilities: 6082, 6330, 6083; Investments: 689, 721, 971.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 843, 737, 723; Net Cash Flow: 95, 32, -50; Free Cash Flow: 763, 635, 644.

**Agent's doc-grounded read:** Positive read: docs provide at least one numeric checkpoint but not a clean forward-guidance signal. Risk read: docs also contain leverage / headwind language that needs monitoring.

## 12. Final call: BUY / HOLD / SELL

**Decision: SELL.** Crompton Greaves Consumer Electricals Ltd. scores **41.01/100**. The strongest pillars are **F&O tradeability 10.00/10, Institutional flow 9.00/9, Balance sheet 7.40/10**, while the weakest are **Promoter 0.00/9, Valuation 1.55/13**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **SELL** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Institutional flow 9.00/9, Balance sheet 7.40/10 |
| Key risk | Promoter 0.00/9, Valuation 1.55/13 |

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `CROMPTON` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 1800 / 1800 |
| Last close used | ₹285 |
| Contract value at CMP | ₹5.13 Lakh |
| Est. initial margin (~20%) | ₹1.03 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 4 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.31 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹5.13 Lakh | ₹1.03 Lakh | ₹-153,900 | ₹-102,600 | ₹-51,300 | ₹51,300 | ₹102,600 | ₹153,900 |
| 2× | 2 | ₹10.26 Lakh | ₹2.05 Lakh | ₹-307,800 | ₹-205,200 | ₹-102,600 | ₹102,600 | ₹205,200 | ₹307,800 |
| 3× | 3 | ₹15.39 Lakh | ₹3.08 Lakh | ₹-461,700 | ₹-307,800 | ₹-153,900 | ₹153,900 | ₹307,800 | ₹461,700 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹5.13 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹1.03 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹1.03 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** avoid futures; if already exposed, use the contract only to reduce/hedge, not to add risk. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹5.13 Lakh with only ₹1.03 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **SELL**
