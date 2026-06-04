# 202. PG Electroplast Ltd. (`PGEL`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#152**  •  Output rank/file id: **202**  •  Composite score: **47.72/100**  •  Final call: **SELL**  •  F&O eligible_

**Sector:** Consumer Durables  •  **Industry:** Consumer Electronics
**Local sources:** `data/screener_pages/PGEL.html` and `data/docs/PGEL/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹496 | Market cap | ₹14,159 Cr |
| Stock P/E | 51.1 | P/B (calc.) | 4.86× |
| Book value | ₹ 102 | Dividend yield | 0.05 % |
| ROE | 14.9 % | ROCE | 19.4 % |
| 52w high / low | ₹ 864 / 437 | 52w range position | 13.8% |
| Promoter holding | 43.4% | FII / DII | 9.8% / 24.5% |
| F&O lot size | 950 | 1-lot contract / margin | ₹4.71 Lakh / ₹0.94 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/PGEL.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#152** in the local next-250 interleaved batch manifest; market cap is **₹14,159 Cr**.
- **Composite score:** **47.72/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 5.57/9.
- **Weakest pillars from `score_components`:** Valuation 1.55/13, Growth 6.00/22.
- **F&O implementation is available:** lot size 950 for MAY-26; one lot controls ₹4.71 Lakh and needs roughly ₹0.94 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 6.00 | 22 | Weak / mixed; diligence focus. |
| Quality | 7.00 | 18 | Weak / mixed; diligence focus. |
| Valuation | 1.55 | 13 | Major drag on the composite score. |
| Balance sheet | 4.60 | 10 | Weak / mixed; diligence focus. |
| Institutional flow | 5.57 | 9 | Adequate but needs evidence from latest results. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 4.00 | 9 | Weak / mixed; diligence focus. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **47.72** | **100** | **SELL zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** 64.0%  •  **TTM:** 36.0%
- **Compounded profit growth:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** 100.0%  •  **TTM:** 31.0%
- **Stock price CAGR:** **10 Years:** 44.0%  •  **5 Years:** 73.0%  •  **3 Years:** 50.0%  •  **1 Year:** -41.0%
- **Return on equity:** **10 Years:** —  •  **5 Years:** 16.0%  •  **3 Years:** 17.0%  •  **Last Year:** 15.0%

**Read-through:** growth ranges were incomplete in the cached Screener page, so the Growth pillar is treated cautiously.

## 5. Latest quarter

_Latest parsed quarter: **Dec 2025**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 1,412.00 | 968.00 | 45.9% | 1910 → 1504 → 655 → 1412 |
| Operating / financing profit | 117.00 | 85.00 | 37.6% | 212 → 121 → 30 → 117 |
| Margin % | 8.00 | 9.00 | -11.1% | 11 → 8 → 5 → 8 |
| Net profit | 62.00 | 40.00 | 55.0% | 145 → 67 → 3 → 62 |
| EPS | 2.17 | 1.40 | 55.0% | 5.13 → 2.36 → 0.10 → 2.17 |

Batch latest-quarter snapshot also records: Sales 1412.0, Operating Profit 117.0, OPM % 8.0, Net Profit 62.0, EPS in Rs 2.17.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company is expected to give good quarter

**Cons**
- Promoter holding has decreased over last 3 years: -17.9%

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 43.72% | 43.60% | 43.41% | 43.41% | falling |
| FIIs | 13.02% | 11.45% | 10.59% | 9.75% | falling |
| DIIs | 18.09% | 18.83% | 22.66% | 24.49% | rising |
| Public | 25.11% | 26.10% | 23.06% | 22.35% | falling |
| Others | 0.06% | 0.00% | 0.27% | 0.01% | falling |

Latest snapshot: Promoters **43.4%**, FIIs **9.8%**, DIIs **24.5%**, Public **22.4%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Consumer Durables / Consumer Electronics**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `CROMPTON` | Crompton Greaves Consumer Electricals Ltd. | Consumer Durables / Consumer Durables | ₹18,326 Cr | 41.01 |
| `LGEINDIA` | LG Electronics India Ltd. | Consumer Durables / Consumer Durables | ₹0 Cr | 14.89 |
| `AMBER` | Amber Enterprises India Ltd. | Consumer Durables / Consumer Durables | ₹29,200 Cr | 51.31 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **47.72/100** with strongest pillars **F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 5.57/9** is not enough to offset the weak score; it remains a watchlist-only name.
- Screener quality metrics show **ROCE 19.4 %** and **ROE 14.9 %**, which support the Quality pillar if sustainable.
- Cached disclosure evidence includes: “our -- and in our washers, we grew our business by 45%. With this quarterly performance, we have been able to grow our RAC business by 27% in 9 months of FY '26 despite the industry posting an almost 15% to 20% decline in the same period. Our washing machine business also has shown a robust growth of 46% in the 9 months of FY '26. Our television joint ven...” — `transcript_Feb_2026_40d35cf1-6bfd-4a63-9b7c-0702b553bade.txt`.

**Bear case**
- Weakest pillars are **Valuation 1.55/13, Growth 6.00/22**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Promoter holding has decreased over last 3 years: -17.9%.
- Valuation is demanding: cached Screener P/E is **51.1** and calculated P/B is **4.86×**.

**Neutral synthesis**
- Neutral stance: use the call **SELL** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹496 and range position is 13.8%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **SELL** |
| Entry zone | ₹372–₹496 (only a deep-value/watchlist level; no fresh buy now) |
| Initial sizing in ₹1 Cr basket | **0% fresh allocation** |
| Stop / thesis break | ₹436 or if the weakest pillars (Valuation 1.55/13, Growth 6.00/22) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹446 |

Execution: no fresh cash allocation. Existing holders should reduce/exit on strength unless the next disclosure cycle repairs the scorecard.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_Feb_2026_c4d71ef1-4ce5-4a8e-9c6b-ba3ed5ba7494.pdf`
- `presentation_Feb_2026_c4d71ef1-4ce5-4a8e-9c6b-ba3ed5ba7494.txt`
- `transcript_Feb_2026_40d35cf1-6bfd-4a63-9b7c-0702b553bade.pdf`
- `transcript_Feb_2026_40d35cf1-6bfd-4a63-9b7c-0702b553bade.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| RAC | “our -- and in our washers, we grew our business by 45%. With this quarterly performance, we have been able to grow our RAC business by 27% in 9 months of FY '26 despite the industry posting an almost 15% to 20% decline in the same period. Our washing machine business also has shown a robust growth of 46% in the 9 months of FY '26. Our television joint ven...” | `transcript_Feb_2026_40d35cf1-6bfd-4a63-9b7c-0702b553bade.txt` |
| washing | “PCB Assemblies Specialized AC Components PU & Powder Paintshops Tool Manufacturing 4 Industries Served Air Conditioners Washing Machines LED Televisions Air Coolers Automotive Components Bathroom Fittings Consumer Electronics 5 Key Financials 263 369 405 512 642 706 1116 2164 2760 4905 0 1000 2000 3000 4000 5000 REVENUES (Figures in INR Crores) 21 24 30 3...” | `presentation_Feb_2026_c4d71ef1-4ce5-4a8e-9c6b-ba3ed5ba7494.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 435, 384, 590; Reserves: 1012, 2800, 2874; Total Liabilities: 2310, 5123, 4665; Investments: 6, 8, 9.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 46, 188, -77; Net Cash Flow: -15, 22, 51; Free Cash Flow: -108, -37, -564.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language. Risk read: docs also contain leverage / headwind language that needs monitoring.

## 12. Final call: BUY / HOLD / SELL

**Decision: SELL.** PG Electroplast Ltd. scores **47.72/100**. The strongest pillars are **F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 5.57/9**, while the weakest are **Valuation 1.55/13, Growth 6.00/22**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **SELL** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 5.57/9 |
| Key risk | Valuation 1.55/13, Growth 6.00/22 |

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `PGEL` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 950 / 950 |
| Last close used | ₹496 |
| Contract value at CMP | ₹4.71 Lakh |
| Est. initial margin (~20%) | ₹0.94 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 5 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.28 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹4.71 Lakh | ₹0.94 Lakh | ₹-141,360 | ₹-94,240 | ₹-47,120 | ₹47,120 | ₹94,240 | ₹141,360 |
| 2× | 2 | ₹9.42 Lakh | ₹1.88 Lakh | ₹-282,720 | ₹-188,480 | ₹-94,240 | ₹94,240 | ₹188,480 | ₹282,720 |
| 3× | 3 | ₹14.14 Lakh | ₹2.83 Lakh | ₹-424,080 | ₹-282,720 | ₹-141,360 | ₹141,360 | ₹282,720 | ₹424,080 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹4.71 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹0.94 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹0.94 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** avoid futures; if already exposed, use the contract only to reduce/hedge, not to add risk. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹4.71 Lakh with only ₹0.94 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **SELL**
