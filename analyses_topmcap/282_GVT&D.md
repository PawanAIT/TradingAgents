# 282. GE Vernova T&D India Ltd. (`GVT&D`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#232**  •  Output rank/file id: **282**  •  Composite score: **25.18/100**  •  Final call: **SELL**  •  Cash-only (not F&O eligible)_

**Sector:** Capital Goods  •  **Industry:** Heavy Electrical Equipment
**Local sources:** `data/screener_pages/GVT&D.html` and `data/docs/GVT&D/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹4,351 | Market cap | ₹111,403 Cr |
| Stock P/E | 597 | P/B (calc.) | 103.84× |
| Book value | ₹ 41.9 | Dividend yield | 0.11 % |
| ROE | 18.6 % | ROCE | % |
| 52w high / low | ₹ 4,850 / 1,691 | 52w range position | 84.2% |
| Promoter holding | 51.0% | FII / DII | 20.4% / 21.4% |
| F&O lot size | Not F&O eligible | 1-lot contract / margin | — |

Source: cached Screener HTML top-ratios in `data/screener_pages/GVT&D.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#232** in the local next-250 interleaved batch manifest; market cap is **₹111,403 Cr**.
- **Composite score:** **25.18/100** across 8 pillars.
- **Strongest pillars from `score_components`:** Promoter 9.00/9, Momentum / consistency 9.00/9, Institutional flow 6.57/9.
- **Weakest pillars from `score_components`:** Balance sheet 0.00/10, Quality 0.00/18.
- **F&O implementation is unavailable:** this name can only be expressed through equity/cash in this workflow.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 0.00 | 22 | Major drag on the composite score. |
| Quality | 0.00 | 18 | Major drag on the composite score. |
| Valuation | 0.61 | 13 | Major drag on the composite score. |
| Balance sheet | 0.00 | 10 | Major drag on the composite score. |
| Institutional flow | 6.57 | 9 | Adequate but needs evidence from latest results. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| F&O tradeability | 0.00 | 10 | Cash-only: no NSE futures contract in the batch metadata. |
| **Total** | **25.18** | **100** | **SELL zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** —  •  **TTM:** —
- **Compounded profit growth:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** —  •  **TTM:** —
- **Stock price CAGR:** **10 Years:** 28.0%  •  **5 Years:** 102.0%  •  **3 Years:** 171.0%  •  **1 Year:** 157.0%
- **Return on equity:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** —  •  **Last Year:** 19.0%

**Read-through:** growth ranges were incomplete in the cached Screener page, so the Growth pillar is treated cautiously.

## 5. Latest quarter

_Latest parsed quarter: **Not parsed**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Quarterly table | Not parsed | — | — | Cached Screener page has no usable recent quarterly row. |

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- _None flagged in the cached Screener page._

**Cons**
- Stock is trading at 104 times its book value
- Company has high debtors of 194 days.
- Promoter holding has decreased over last 3 years: -24.0%

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 51.00% | 51.00% | 51.00% | 51.00% | broadly flat |
| FIIs | 14.49% | 16.15% | 18.46% | 20.39% | rising |
| DIIs | 26.75% | 25.20% | 23.27% | 21.39% | falling |
| Public | 7.74% | 7.66% | 7.26% | 7.22% | falling |

Latest snapshot: Promoters **51.0%**, FIIs **20.4%**, DIIs **21.4%**, Public **7.2%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Capital Goods / Heavy Electrical Equipment**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `MAZDOCK` | Mazagoan Dock Shipbuilders Ltd. | Capital Goods / Capital Goods | ₹101,471 Cr | 68.44 |
| `SIEMENS` | Siemens Ltd. | Capital Goods / Capital Goods | ₹125,773 Cr | 46.58 |
| `ASHOKLEY` | Ashok Leyland Ltd. | Capital Goods / Capital Goods | ₹89,878 Cr | 74.85 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **25.18/100** with strongest pillars **Promoter 9.00/9, Momentum / consistency 9.00/9, Institutional flow 6.57/9** is not enough to offset the weak score; it remains a watchlist-only name.
- Screener quality metrics show **ROE 18.6 %**; ROCE was blank in the cached top-ratios field, which reinforces the low Quality pillar and the need for caution.
- Cached disclosure evidence includes: “mance, we had a productive strong quarter of robust demand, significant revenue growth and EBITDA margin expansion. Our order book remained strong in Q3, and we saw bookings of INR29.4 billion, up by 41% year -on-year, compared to INR20.8 billion in quarter ended December 2024. The numbers exclude the Adani Khavda HVDC project, which will be reported in s...” — `transcript_Feb_2026_b2670282-6ba5-4675-bdeb-4f0f79acf91b.txt`.

**Bear case**
- Weakest pillars are **Balance sheet 0.00/10, Quality 0.00/18**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Stock is trading at 104 times its book value; Company has high debtors of 194 days..
- Valuation is demanding: cached Screener P/E is **597** and calculated P/B is **103.84×**.

**Neutral synthesis**
- Neutral stance: use the call **SELL** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹4,351 and range position is 84.2%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **SELL** |
| Entry zone | ₹3,263–₹4,351 (only a deep-value/watchlist level; no fresh buy now) |
| Initial sizing in ₹1 Cr basket | **0% fresh allocation** |
| Stop / thesis break | ₹3,829 or if the weakest pillars (Balance sheet 0.00/10, Quality 0.00/18) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹3,916 |

Execution: no fresh cash allocation. Existing holders should reduce/exit on strength unless the next disclosure cycle repairs the scorecard.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_Feb_2026_9fcddcc8-45b4-4318-aad9-dba9f05bf5cb.pdf`
- `presentation_Feb_2026_9fcddcc8-45b4-4318-aad9-dba9f05bf5cb.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`
- `transcript_Feb_2026_b2670282-6ba5-4675-bdeb-4f0f79acf91b.pdf`
- `transcript_Feb_2026_b2670282-6ba5-4675-bdeb-4f0f79acf91b.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| order | “mance, we had a productive strong quarter of robust demand, significant revenue growth and EBITDA margin expansion. Our order book remained strong in Q3, and we saw bookings of INR29.4 billion, up by 41% year -on-year, compared to INR20.8 billion in quarter ended December 2024. The numbers exclude the Adani Khavda HVDC project, which will be reported in s...” | `transcript_Feb_2026_b2670282-6ba5-4675-bdeb-4f0f79acf91b.txt` |
| numeric excerpt | “Regd. Office: A-18, First Floor, FIEE Complex Okhla Industrial Area Phase II, New Delhi – 110020 (India). Tel.: +91-11- 41610660 January 28, 2026 Sub: Analyst Presentation Pursuant to Regulation 30 of the SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015 and further to our letter dated January 22, 202 6, please find attached presen” | `presentation_Feb_2026_9fcddcc8-45b4-4318-aad9-dba9f05bf5cb.txt` |
| numeric excerpt | “Regd. Office: A-18, First Floor, FIEE Complex Okhla Industrial Area Phase II, New Delhi – 110020 (India). Tel.: +91-11- 41610660 Sub: Intimation of Earnings Conference call with Analysts / Institutional Investors Pursuant to Regulation 30 of the SEBI (Listing Obligations and Disclosure Requirements) Regulations, 2015 , this is to inform that an Earnings” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 896; Reserves: 955; Total Liabilities: 4468; Investments: -0.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 108; Net Cash Flow: -13; Free Cash Flow: -6.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language, docs include operating KPI or margin evidence. Risk read: absence of a clear risk quote in the selected excerpts is not evidence that no risk exists.

## 12. Final call: BUY / HOLD / SELL

**Decision: SELL.** GE Vernova T&D India Ltd. scores **25.18/100**. The strongest pillars are **Promoter 9.00/9, Momentum / consistency 9.00/9, Institutional flow 6.57/9**, while the weakest are **Balance sheet 0.00/10, Quality 0.00/18**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

This name is **cash-only** — no NSE futures contract is available in the batch metadata, so the user's preferred futures instrument is not on the table.

| Portfolio cell | View |
|---|---|
| Rating | **SELL** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | Promoter 9.00/9, Momentum / consistency 9.00/9, Institutional flow 6.57/9 |
| Key risk | Balance sheet 0.00/10, Quality 0.00/18 |

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. Not F&O eligible — equity-only

Not F&O eligible — equity-only.

FINAL TRANSACTION PROPOSAL: **SELL**
