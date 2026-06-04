# 82. Angel One Ltd. (`ANGELONE`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#32**  •  Output rank/file id: **82**  •  Composite score: **70.80/100**  •  Final call: **BUY**  •  F&O eligible_

**Sector:** Financial Services  •  **Industry:** Stockbroking & Allied
**Local sources:** `data/screener_pages/ANGELONE.html` and `data/docs/ANGELONE/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹298 | Market cap | ₹27,132 Cr |
| Stock P/E | 29.6 | P/B (calc.) | 4.43× |
| Book value | ₹ 67.2 | Dividend yield | 1.61 % |
| ROE | 15.6 % | ROCE | 14.8 % |
| 52w high / low | ₹ 335 / 209 | 52w range position | 70.6% |
| Promoter holding | 28.8% | FII / DII | 12.8% / 18.9% |
| F&O lot size | 2500 | 1-lot contract / margin | ₹7.45 Lakh / ₹1.49 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/ANGELONE.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#32** in the local next-250 interleaved batch manifest; market cap is **₹27,132 Cr**.
- **Composite score:** **70.80/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Balance sheet 10.00/10, Momentum / consistency 8.17/9.
- **Weakest pillars from `score_components`:** Promoter 4.00/9, Quality 10.17/18.
- **F&O implementation is available:** lot size 2500 for MAY-26; one lot controls ₹7.45 Lakh and needs roughly ₹1.49 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 14.67 | 22 | Adequate but needs evidence from latest results. |
| Quality | 10.17 | 18 | Adequate but needs evidence from latest results. |
| Valuation | 8.56 | 13 | Adequate but needs evidence from latest results. |
| Balance sheet | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| Institutional flow | 5.23 | 9 | Adequate but needs evidence from latest results. |
| Promoter | 4.00 | 9 | Weak / mixed; diligence focus. |
| Momentum / consistency | 8.17 | 9 | Strong pillar; supports inclusion / sizing. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **70.80** | **100** | **BUY zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** 28.0%  •  **5 Years:** 32.0%  •  **3 Years:** 20.0%  •  **TTM:** -2.0%
- **Compounded profit growth:** **10 Years:** 40.0%  •  **5 Years:** 25.0%  •  **3 Years:** 1.0%  •  **TTM:** -22.0%
- **Stock price CAGR:** **10 Years:** —  •  **5 Years:** 35.0%  •  **3 Years:** 31.0%  •  **1 Year:** 20.0%
- **Return on equity:** **10 Years:** 28.0%  •  **5 Years:** 29.0%  •  **3 Years:** 25.0%  •  **Last Year:** 16.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **32.0% / 25.0%**, with TTM profit growth at **-22.0%**. This is the core growth evidence behind the **Growth 14.67/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 1,459.00 | 1,056.00 | 38.2% | 1141 → 1202 → 1335 → 1459 |
| Operating / financing profit | 599.00 | 343.00 | 74.6% | 275 → 415 → 529 → 599 |
| Margin % | 41.00 | 32.00 | 28.1% | 24 → 35 → 40 → 41 |
| Net profit | 320.00 | 175.00 | 82.9% | 114 → 212 → 269 → 320 |
| EPS | 3.52 | 1.93 | 82.4% | 1.26 → 2.33 → 2.96 → 3.52 |

Batch latest-quarter snapshot also records: Sales 1459.0, Operating Profit 599.0, OPM % 41.0, Net Profit 320.0, EPS in Rs 3.52.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company has a good return on equity (ROE) track record: 3 Years ROE 25.1%
- Company's median sales growth is 26.8% of last 10 years

**Cons**
- Promoter holding has decreased over last 3 years: -9.68%

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 28.97% | 28.92% | 28.87% | 28.80% | falling |
| FIIs | 14.66% | 13.11% | 12.45% | 12.81% | falling |
| DIIs | 16.43% | 14.87% | 18.11% | 18.88% | rising |
| Public | 39.93% | 43.11% | 40.57% | 39.52% | falling |

Latest snapshot: Promoters **28.8%**, FIIs **12.8%**, DIIs **18.9%**, Public **39.5%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Financial Services / Stockbroking & Allied**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `PNBHOUSING` | PNB Housing Finance Ltd. | Financial Services / Financial Services | ₹27,754 Cr | 50.73 |
| `NIACL` | The New India Assurance Company Ltd. | Financial Services / Financial Services | ₹27,759 Cr | 25.39 |
| `MANAPPURAM` | Manappuram Finance Ltd. | Financial Services / Financial Services | ₹26,211 Cr | 40.45 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **70.80/100** with strongest pillars **F&O tradeability 10.00/10, Balance sheet 10.00/10, Momentum / consistency 8.17/9** supports a candidate allocation in the next-250 screen.
- Screener quality metrics show **ROCE 14.8 %** and **ROE 15.6 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 32.0% / 25.0%**.
- Cached disclosure evidence includes: “ership remains low, le aving a long runway for growth. Our average daily orders have recovered well , and our operating margins are back within our guided range. This has been supported by deeper and more active participation on the platform, reinforcing our confidence in the structural drivers of our business. Angel One Limited April 17, 2026 Page 3 of 2...” — `transcript_Apr_2026_8b3b207f-bdf6-4a46-be61-e0b1f87ae954.txt`.

**Bear case**
- Weakest pillars are **Promoter 4.00/9, Quality 10.17/18**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Promoter holding has decreased over last 3 years: -9.68%.

**Neutral synthesis**
- Neutral stance: use the call **BUY** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹298 and range position is 70.6%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **BUY** |
| Entry zone | ₹277–₹304 (stagger, do not chase) |
| Initial sizing in ₹1 Cr basket | **3-5%** |
| Stop / thesis break | ₹253 or if the weakest pillars (Promoter 4.00/9, Quality 10.17/18) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹268 |

Execution: buy 50% of intended cash size near the entry zone, add 25% on a 5-7% pullback, and reserve 25% for post-result confirmation.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_Apr_2026_a618603c-0dca-49ca-bfcf-884c53f2a6b6.pdf`
- `presentation_Apr_2026_a618603c-0dca-49ca-bfcf-884c53f2a6b6.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`
- `transcript_Apr_2026_8b3b207f-bdf6-4a46-be61-e0b1f87ae954.pdf`
- `transcript_Apr_2026_8b3b207f-bdf6-4a46-be61-e0b1f87ae954.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| margin | “ership remains low, le aving a long runway for growth. Our average daily orders have recovered well , and our operating margins are back within our guided range. This has been supported by deeper and more active participation on the platform, reinforcing our confidence in the structural drivers of our business. Angel One Limited April 17, 2026 Page 3 of 2...” | `transcript_Apr_2026_8b3b207f-bdf6-4a46-be61-e0b1f87ae954.txt` |
| client | “avings 15.1%^ (FY25) Flows of Equity + MF in Gross Financial Assets Highly Under-Penetrated >45 mn (Mar ‘26) NSE Active Clients ~3.2% of Total Population ~128 mn (Feb ‘26) Unique Demat Account by PANs on NSE ~1.0 bn Working Age Indians ~1.5 bn ~29 yrs – Median Age 5 Fintechs Driving India’s Equity Culture India Per Capita Income (US$ ‘000) 2.8 4.3 2025E 2...” | `presentation_Apr_2026_a618603c-0dca-49ca-bfcf-884c53f2a6b6.txt` |
| margin | “ership remains low, le aving a long runway for growth. Our average daily orders have recovered well , and our operating margins are back within our guided range. This has been supported by deeper and more active participation on the platform, reinforcing our confidence in the structural drivers of our business. Angel One Limited April 17, 2026 Page 3 of 2...” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 2541, 3414, 7951; Reserves: 2955, 5531, 6027; Total Liabilities: 13254, 16889, 23904; Investments: 0, 202, 257.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: -330, -1860, -4142; Net Cash Flow: 910, -284, -597; Free Cash Flow: -537, -2023, -4222.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language, docs include operating KPI or margin evidence. Risk read: absence of a clear risk quote in the selected excerpts is not evidence that no risk exists.

## 12. Final call: BUY / HOLD / SELL

**Decision: BUY.** Angel One Ltd. scores **70.80/100**. The strongest pillars are **F&O tradeability 10.00/10, Balance sheet 10.00/10, Momentum / consistency 8.17/9**, while the weakest are **Promoter 4.00/9, Quality 10.17/18**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **BUY** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Balance sheet 10.00/10, Momentum / consistency 8.17/9 |
| Key risk | Promoter 4.00/9, Quality 10.17/18 |

FINAL TRANSACTION PROPOSAL: **BUY**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `ANGELONE` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 2500 / 2500 |
| Last close used | ₹298 |
| Contract value at CMP | ₹7.45 Lakh |
| Est. initial margin (~20%) | ₹1.49 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 3 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.45 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹7.45 Lakh | ₹1.49 Lakh | ₹-223,500 | ₹-149,000 | ₹-74,500 | ₹74,500 | ₹149,000 | ₹223,500 |
| 2× | 2 | ₹14.90 Lakh | ₹2.98 Lakh | ₹-447,000 | ₹-298,000 | ₹-149,000 | ₹149,000 | ₹298,000 | ₹447,000 |
| 3× | 3 | ₹22.35 Lakh | ₹4.47 Lakh | ₹-670,500 | ₹-447,000 | ₹-223,500 | ₹223,500 | ₹447,000 | ₹670,500 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹7.45 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹1.49 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹1.49 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** cash core with an optional one-lot futures overlay only around catalysts/results. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹7.45 Lakh with only ₹1.49 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **BUY**
