# 102. Life Insurance Corporation of India (`LICI`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#52**  •  Output rank/file id: **102**  •  Composite score: **65.31/100**  •  Final call: **BUY**  •  F&O eligible_

**Sector:** Financial Services  •  **Industry:** Life Insurance
**Local sources:** `data/screener_pages/LICI.html` and `data/docs/LICI/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹787 | Market cap | ₹497,936 Cr |
| Stock P/E | 9.39 | P/B (calc.) | 3.51× |
| Book value | ₹ 224 | Dividend yield | 1.52 % |
| ROE | 45.7 % | ROCE | 53.1 % |
| 52w high / low | ₹ 980 / 722 | 52w range position | 25.2% |
| Promoter holding | 96.5% | FII / DII | 0.3% / 1.3% |
| F&O lot size | 700 | 1-lot contract / margin | ₹5.51 Lakh / ₹1.10 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/LICI.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#52** in the local next-250 interleaved batch manifest; market cap is **₹497,936 Cr**.
- **Composite score:** **65.31/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Quality 15.00/18, Growth 15.39/22.
- **Weakest pillars from `score_components`:** Institutional flow 0.26/9, Momentum / consistency 4.64/9.
- **F&O implementation is available:** lot size 700 for MAY-26; one lot controls ₹5.51 Lakh and needs roughly ₹1.10 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 15.39 | 22 | Adequate but needs evidence from latest results. |
| Quality | 15.00 | 18 | Strong pillar; supports inclusion / sizing. |
| Valuation | 9.02 | 13 | Adequate but needs evidence from latest results. |
| Balance sheet | 6.00 | 10 | Adequate but needs evidence from latest results. |
| Institutional flow | 0.26 | 9 | Major drag on the composite score. |
| Promoter | 5.00 | 9 | Adequate but needs evidence from latest results. |
| Momentum / consistency | 4.64 | 9 | Adequate but needs evidence from latest results. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **65.31** | **100** | **BUY zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** —  •  **5 Years:** 7.0%  •  **3 Years:** 7.0%  •  **TTM:** 7.0%
- **Compounded profit growth:** **10 Years:** —  •  **5 Years:** 78.0%  •  **3 Years:** 127.0%  •  **TTM:** 23.0%
- **Stock price CAGR:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** 12.0%  •  **1 Year:** -5.0%
- **Return on equity:** **10 Years:** —  •  **5 Years:** 62.0%  •  **3 Years:** 63.0%  •  **Last Year:** 46.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **7.0% / 78.0%**, with TTM profit growth at **23.0%**. This is the core growth evidence behind the **Growth 15.39/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Dec 2025**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 235,954.00 | 203,751.00 | 15.8% | 243134 → 224671 → 241524 → 235954 |
| Operating / financing profit | 12,366.00 | 11,934.00 | 3.6% | 21514 → 10474 → 9492 → 12366 |
| Margin % | 5.00 | 6.00 | -16.7% | 9 → 5 → 4 → 5 |
| Net profit | 12,908.00 | 11,009.00 | 17.2% | 19039 → 10955 → 10096 → 12908 |
| EPS | 20.44 | 17.40 | 17.5% | 30.10 → 17.32 → 15.97 → 20.44 |

Batch latest-quarter snapshot also records: Sales 235954.0, Operating Profit 12366.0, OPM % 5.0, Net Profit 12908.0, EPS in Rs 20.44.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company is almost debt free.
- Company has delivered good profit growth of 77.7% CAGR over last 5 years
- Company has a good return on equity (ROE) track record: 3 Years ROE 62.9%

**Cons**
- The company has delivered a poor sales growth of 7.22% over past five years.
- Tax rate seems low

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 96.50% | 96.50% | 96.50% | 96.50% | broadly flat |
| FIIs | 0.11% | 0.13% | 0.20% | 0.31% | rising |
| DIIs | 1.37% | 1.35% | 1.33% | 1.27% | falling |
| Public | 2.02% | 2.03% | 1.96% | 1.90% | falling |

Latest snapshot: Promoters **96.5%**, FIIs **0.3%**, DIIs **1.3%**, Public **1.9%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Financial Services / Life Insurance**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `BAJFINANCE` | Bajaj Finance Ltd. | Financial Services / Financial Services | ₹558,062 Cr | 62.56 |
| `AXISBANK` | Axis Bank Ltd. | Financial Services / Financial Services | ₹390,191 Cr | 51.39 |
| `KOTAKBANK` | Kotak Mahindra Bank Ltd. | Financial Services / Financial Services | ₹375,528 Cr | 43.63 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **65.31/100** with strongest pillars **F&O tradeability 10.00/10, Quality 15.00/18, Growth 15.39/22** supports a candidate allocation in the next-250 screen.
- Screener quality metrics show **ROCE 53.1 %** and **ROE 45.7 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 7.0% / 78.0%**.
- Cached disclosure evidence includes: “red to Rs. 29,138 Crore for nine months ended December 31st, 2024 registering a growth of 16.68% on Year on Year basis. VNB and VNB Margins: The net VNB has registered a growth of 27.96% on Year on Year basis to Rs.8,288 Crore for the nine months ended December 31st, 2025 from Rs.6,477 Crore for the nine months ended Life Insurance Corporation February 05...” — `transcript_Feb_2026_315382f7-76e8-42ba-b8bb-a6546f54c273.txt`.

**Bear case**
- Weakest pillars are **Institutional flow 0.26/9, Momentum / consistency 4.64/9**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: The company has delivered a poor sales growth of 7.22% over past five years.; Tax rate seems low.

**Neutral synthesis**
- Neutral stance: use the call **BUY** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹787 and range position is 25.2%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **BUY** |
| Entry zone | ₹732–₹803 (stagger, do not chase) |
| Initial sizing in ₹1 Cr basket | **3-5%** |
| Stop / thesis break | ₹669 or if the weakest pillars (Institutional flow 0.26/9, Momentum / consistency 4.64/9) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹708 |

Execution: buy 50% of intended cash size near the entry zone, add 25% on a 5-7% pullback, and reserve 25% for post-result confirmation.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_Feb_2026_48ceddad-0897-45a3-b6e1-f664b2b6160d.pdf`
- `presentation_Feb_2026_48ceddad-0897-45a3-b6e1-f664b2b6160d.txt`
- `transcript_Feb_2026_315382f7-76e8-42ba-b8bb-a6546f54c273.pdf`
- `transcript_Feb_2026_315382f7-76e8-42ba-b8bb-a6546f54c273.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| VNB | “red to Rs. 29,138 Crore for nine months ended December 31st, 2024 registering a growth of 16.68% on Year on Year basis. VNB and VNB Margins: The net VNB has registered a growth of 27.96% on Year on Year basis to Rs.8,288 Crore for the nine months ended December 31st, 2025 from Rs.6,477 Crore for the nine months ended Life Insurance Corporation February 05...” | `transcript_Feb_2026_315382f7-76e8-42ba-b8bb-a6546f54c273.txt` |
| VNB | “9102.59%C Total Individual (A+B)24,612 27,55211.95%D Group13,363 16,45523.14%E Total APE (C+D) 37,975 44,00715.88%F Net VNB6,477 8,288 27.96%G Net VNB Margin(F/E)17.1% 18.8%1.70% (Abs.)15Source Corporation data; Figures may not add up to total due to rounding off. Annualized Premium Equivalent (APE)/VNB/VNB MarginAmount INR Crore Rising share of Non-Par i...” | `presentation_Feb_2026_48ceddad-0897-45a3-b6e1-f664b2b6160d.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 0, 0, 1; Reserves: 76422, 120901, 135608; Total Liabilities: 5316047, 5660568, 5911256; Investments: 4976133, 5298429, 5571626.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 54519, 26548, -9145; Net Cash Flow: 722, -3574, 27893; Free Cash Flow: 53976, 25835, -9860.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language, docs include operating KPI or margin evidence. Risk read: absence of a clear risk quote in the selected excerpts is not evidence that no risk exists.

## 12. Final call: BUY / HOLD / SELL

**Decision: BUY.** Life Insurance Corporation of India scores **65.31/100**. The strongest pillars are **F&O tradeability 10.00/10, Quality 15.00/18, Growth 15.39/22**, while the weakest are **Institutional flow 0.26/9, Momentum / consistency 4.64/9**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **BUY** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Quality 15.00/18, Growth 15.39/22 |
| Key risk | Institutional flow 0.26/9, Momentum / consistency 4.64/9 |

FINAL TRANSACTION PROPOSAL: **BUY**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `LICI` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 700 / 700 |
| Last close used | ₹787 |
| Contract value at CMP | ₹5.51 Lakh |
| Est. initial margin (~20%) | ₹1.10 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 4 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.33 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹5.51 Lakh | ₹1.10 Lakh | ₹-165,270 | ₹-110,180 | ₹-55,090 | ₹55,090 | ₹110,180 | ₹165,270 |
| 2× | 2 | ₹11.02 Lakh | ₹2.20 Lakh | ₹-330,540 | ₹-220,360 | ₹-110,180 | ₹110,180 | ₹220,360 | ₹330,540 |
| 3× | 3 | ₹16.53 Lakh | ₹3.31 Lakh | ₹-495,810 | ₹-330,540 | ₹-165,270 | ₹165,270 | ₹330,540 | ₹495,810 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹5.51 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹1.10 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹1.10 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** cash core with an optional one-lot futures overlay only around catalysts/results. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹5.51 Lakh with only ₹1.10 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **BUY**
