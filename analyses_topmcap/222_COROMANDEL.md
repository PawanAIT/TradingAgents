# 222. Coromandel International Ltd. (`COROMANDEL`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#172**  •  Output rank/file id: **222**  •  Composite score: **44.80/100**  •  Final call: **SELL**  •  Cash-only (not F&O eligible)_

**Sector:** Chemicals  •  **Industry:** Fertilizers
**Local sources:** `data/screener_pages/COROMANDEL.html` and `data/docs/COROMANDEL/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹1,860 | Market cap | ₹54,885 Cr |
| Stock P/E | 27.4 | P/B (calc.) | 4.37× |
| Book value | ₹ 426 | Dividend yield | 0.64 % |
| ROE | 17.0 % | ROCE | 22.8 % |
| 52w high / low | ₹ 2,720 / 1,815 | 52w range position | 5.0% |
| Promoter holding | 56.4% | FII / DII | 13.0% / 18.2% |
| F&O lot size | Not F&O eligible | 1-lot contract / margin | — |

Source: cached Screener HTML top-ratios in `data/screener_pages/COROMANDEL.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#172** in the local next-250 interleaved batch manifest; market cap is **₹54,885 Cr**.
- **Composite score:** **44.80/100** across 8 pillars.
- **Strongest pillars from `score_components`:** Promoter 9.00/9, Balance sheet 6.60/10, Institutional flow 5.16/9.
- **Weakest pillars from `score_components`:** Valuation 2.14/13, Quality 7.11/18.
- **F&O implementation is unavailable:** this name can only be expressed through equity/cash in this workflow.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 10.77 | 22 | Weak / mixed; diligence focus. |
| Quality | 7.11 | 18 | Weak / mixed; diligence focus. |
| Valuation | 2.14 | 13 | Major drag on the composite score. |
| Balance sheet | 6.60 | 10 | Adequate but needs evidence from latest results. |
| Institutional flow | 5.16 | 9 | Adequate but needs evidence from latest results. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 4.02 | 9 | Weak / mixed; diligence focus. |
| F&O tradeability | 0.00 | 10 | Cash-only: no NSE futures contract in the batch metadata. |
| **Total** | **44.80** | **100** | **SELL zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** 11.0%  •  **5 Years:** 17.0%  •  **3 Years:** 2.0%  •  **TTM:** 31.0%
- **Compounded profit growth:** **10 Years:** 19.0%  •  **5 Years:** 9.0%  •  **3 Years:** 0.0%  •  **TTM:** 16.0%
- **Stock price CAGR:** **10 Years:** 24.0%  •  **5 Years:** 19.0%  •  **3 Years:** 24.0%  •  **1 Year:** -24.0%
- **Return on equity:** **10 Years:** 22.0%  •  **5 Years:** 20.0%  •  **3 Years:** 17.0%  •  **Last Year:** 17.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **17.0% / 9.0%**, with TTM profit growth at **16.0%**. This is the core growth evidence behind the **Growth 10.77/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 6,004.00 | 4,988.00 | 20.4% | 7042 → 9654 → 8779 → 6004 |
| Operating / financing profit | 488.00 | 409.00 | 19.3% | 782 → 1147 → 800 → 488 |
| Margin % | 8.00 | 8.00 | 0.0% | 11 → 12 → 9 → 8 |
| Net profit | 115.00 | 578.00 | -80.1% | 502 → 793 → 488 → 115 |
| EPS | 4.74 | 19.67 | -75.9% | 17.13 → 27.31 → 17.15 → 4.74 |

Batch latest-quarter snapshot also records: Sales 6004.0, Operating Profit 488.0, OPM % 8.0, Net Profit 115.0, EPS in Rs 4.74.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- _None flagged in the cached Screener page._

**Cons**
- Promoter holding has decreased over last quarter: -0.51%
- Debtor days have increased from 30.3 to 49.2 days.

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 56.90% | 56.88% | 56.86% | 56.35% | falling |
| FIIs | 14.28% | 14.51% | 13.79% | 13.02% | falling |
| DIIs | 15.86% | 15.78% | 16.69% | 18.19% | rising |
| Public | 12.85% | 12.73% | 12.54% | 12.24% | falling |
| Others | 0.10% | 0.10% | 0.10% | 0.18% | rising |

Latest snapshot: Promoters **56.4%**, FIIs **13.0%**, DIIs **18.2%**, Public **12.2%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Chemicals / Fertilizers**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `UPL` | UPL Ltd. | Chemicals / Chemicals | ₹53,162 Cr | 45.78 |
| `LINDEINDIA` | Linde India Ltd. | Chemicals / Chemicals | ₹63,003 Cr | 47.46 |
| `PIIND` | PI Industries Ltd. | Chemicals / Chemicals | ₹46,341 Cr | 68.42 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **44.80/100** with strongest pillars **Promoter 9.00/9, Balance sheet 6.60/10, Institutional flow 5.16/9** is not enough to offset the weak score; it remains a watchlist-only name.
- Screener quality metrics show **ROCE 22.8 %** and **ROE 17.0 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 17.0% / 9.0%**.
- Cached disclosure evidence includes: “5 Cr ₹ 376 ₹ 70.23 4 31% * Excluding exceptional items & share of profit/(loss) in JV & Associate 23% Basic EPS -8% -5% Fertiliser Industry: DAP & NPK - Q4 FY26 5 DAP ^ NPK ^ Qty in Lakh MTQty in Lakh MT 6.2 4.9 9.58.7 2.7 14.1 Production Imports Sales* LY CY 31.3 7.9 24.9 27.4 3.8 23.2 Production Imports Sales* LY CY Production growth: 41% Imports growth...” — `presentation_May_2026_Investor-Presentation-Q4-FY26.txt`.

**Bear case**
- Weakest pillars are **Valuation 2.14/13, Quality 7.11/18**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Promoter holding has decreased over last quarter: -0.51%; Debtor days have increased from 30.3 to 49.2 days..

**Neutral synthesis**
- Neutral stance: use the call **SELL** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹1,860 and range position is 5.0%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **SELL** |
| Entry zone | ₹1,395–₹1,860 (only a deep-value/watchlist level; no fresh buy now) |
| Initial sizing in ₹1 Cr basket | **0% fresh allocation** |
| Stop / thesis break | ₹1,637 or if the weakest pillars (Valuation 2.14/13, Quality 7.11/18) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹1,674 |

Execution: no fresh cash allocation. Existing holders should reduce/exit on strength unless the next disclosure cycle repairs the scorecard.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_May_2026_Investor-Presentation-Q4-FY26.pdf`
- `presentation_May_2026_Investor-Presentation-Q4-FY26.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| fertiliser | “5 Cr ₹ 376 ₹ 70.23 4 31% * Excluding exceptional items & share of profit/(loss) in JV & Associate 23% Basic EPS -8% -5% Fertiliser Industry: DAP & NPK - Q4 FY26 5 DAP ^ NPK ^ Qty in Lakh MTQty in Lakh MT 6.2 4.9 9.58.7 2.7 14.1 Production Imports Sales* LY CY 31.3 7.9 24.9 27.4 3.8 23.2 Production Imports Sales* LY CY Production growth: 41% Imports growth...” | `presentation_May_2026_Investor-Presentation-Q4-FY26.txt` |
| numeric excerpt | “Ref. No: 2026-27/008 May 08, 2026 National Stock Exchange of India Limited Exchange Plaza, 5th Floor, Bandra-Kurla Complex, Bandra (E), Mumbai 400 051 Symbol: COROMANDEL BSE Limited, Phiroze Jeejeebhoy Towers, Dalal Street, Mumbai 400 001.p Scrip Code: 506395 Dear Sir / Madam, Sub : Investor Presentation of Conference Call to discuss the Q4FY26 resul” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 492, 780, 1506; Reserves: 9390, 11058, 12528; Total Liabilities: 15845, 18917, 24503; Investments: 854, 1031, 2044.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 1428, 2464, 1558; Net Cash Flow: -273, -872, 168; Free Cash Flow: 910, 2030, 22.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language. Risk read: docs also contain leverage / headwind language that needs monitoring.

## 12. Final call: BUY / HOLD / SELL

**Decision: SELL.** Coromandel International Ltd. scores **44.80/100**. The strongest pillars are **Promoter 9.00/9, Balance sheet 6.60/10, Institutional flow 5.16/9**, while the weakest are **Valuation 2.14/13, Quality 7.11/18**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

This name is **cash-only** — no NSE futures contract is available in the batch metadata, so the user's preferred futures instrument is not on the table.

| Portfolio cell | View |
|---|---|
| Rating | **SELL** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | Promoter 9.00/9, Balance sheet 6.60/10, Institutional flow 5.16/9 |
| Key risk | Valuation 2.14/13, Quality 7.11/18 |

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. Not F&O eligible — equity-only

Not F&O eligible — equity-only.

FINAL TRANSACTION PROPOSAL: **SELL**
