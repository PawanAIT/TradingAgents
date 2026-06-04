# 162. Glaxosmithkline Pharmaceuticals Ltd. (`GLAXO`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#112**  •  Output rank/file id: **162**  •  Composite score: **54.32/100**  •  Final call: **HOLD**  •  Cash-only (not F&O eligible)_

**Sector:** Healthcare  •  **Industry:** Pharmaceuticals
**Local sources:** `data/screener_pages/GLAXO.html` and `data/docs/GLAXO/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹2,412 | Market cap | ₹40,867 Cr |
| Stock P/E | 40.0 | P/B (calc.) | 18.00× |
| Book value | ₹ 134 | Dividend yield | 1.74 % |
| ROE | 48.4 % | ROCE | 65.1 % |
| 52w high / low | ₹ 3,516 / 2,218 | 52w range position | 14.9% |
| Promoter holding | 75.0% | FII / DII | 4.6% / 7.7% |
| F&O lot size | Not F&O eligible | 1-lot contract / margin | — |

Source: cached Screener HTML top-ratios in `data/screener_pages/GLAXO.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#112** in the local next-250 interleaved batch manifest; market cap is **₹40,867 Cr**.
- **Composite score:** **54.32/100** across 8 pillars.
- **Strongest pillars from `score_components`:** Balance sheet 10.00/10, Promoter 9.00/9, Quality 15.00/18.
- **Weakest pillars from `score_components`:** Institutional flow 2.05/9, Valuation 3.74/13.
- **F&O implementation is unavailable:** this name can only be expressed through equity/cash in this workflow.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 9.68 | 22 | Weak / mixed; diligence focus. |
| Quality | 15.00 | 18 | Strong pillar; supports inclusion / sizing. |
| Valuation | 3.74 | 13 | Weak / mixed; diligence focus. |
| Balance sheet | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| Institutional flow | 2.05 | 9 | Major drag on the composite score. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 4.85 | 9 | Adequate but needs evidence from latest results. |
| F&O tradeability | 0.00 | 10 | Cash-only: no NSE futures contract in the batch metadata. |
| **Total** | **54.32** | **100** | **HOLD zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** 3.0%  •  **5 Years:** 5.0%  •  **3 Years:** 6.0%  •  **TTM:** 2.0%
- **Compounded profit growth:** **10 Years:** 11.0%  •  **5 Years:** 16.0%  •  **3 Years:** 20.0%  •  **TTM:** 17.0%
- **Stock price CAGR:** **10 Years:** 4.0%  •  **5 Years:** 10.0%  •  **3 Years:** 24.0%  •  **1 Year:** -14.0%
- **Return on equity:** **10 Years:** 33.0%  •  **5 Years:** 48.0%  •  **3 Years:** 45.0%  •  **Last Year:** 48.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **5.0% / 16.0%**, with TTM profit growth at **17.0%**. This is the core growth evidence behind the **Growth 9.68/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 995.00 | 974.00 | 2.2% | 805 → 980 → 1041 → 995 |
| Operating / financing profit | 351.00 | 333.00 | 5.4% | 251 → 336 → 371 → 351 |
| Margin % | 35.00 | 34.00 | 2.9% | 31 → 34 → 36 → 35 |
| Net profit | 278.00 | 263.00 | 5.7% | 205 → 257 → 296 → 278 |
| EPS | 16.40 | 15.52 | 5.7% | 12.10 → 15.20 → 17.45 → 16.40 |

Batch latest-quarter snapshot also records: Sales 995.0, Operating Profit 351.0, OPM % 35.0, Net Profit 278.0, EPS in Rs 16.4.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company is almost debt free.
- Company has a good return on equity (ROE) track record: 3 Years ROE 44.5%
- Company has been maintaining a healthy dividend payout of 94.6%

**Cons**
- Stock is trading at 18.0 times its book value
- The company has delivered a poor sales growth of 5.49% over past five years.

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 75.00% | 75.00% | 75.00% | 75.00% | broadly flat |
| FIIs | 4.89% | 4.79% | 4.63% | 4.62% | falling |
| DIIs | 7.71% | 7.75% | 7.70% | 7.68% | falling |
| Government | 0.00% | 0.00% | 0.00% | 0.00% | flat / mixed |
| Public | 12.41% | 12.45% | 12.67% | 12.69% | rising |

Latest snapshot: Promoters **75.0%**, FIIs **4.6%**, DIIs **7.7%**, Public **12.7%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Healthcare / Pharmaceuticals**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `AJANTPHARM` | Ajanta Pharmaceuticals Ltd. | Healthcare / Healthcare | ₹39,029 Cr | 54.70 |
| `IPCALAB` | Ipca Laboratories Ltd. | Healthcare / Healthcare | ₹38,143 Cr | 48.19 |
| `ASTERDM` | Aster DM Healthcare Ltd. | Healthcare / Healthcare | ₹38,139 Cr | 43.77 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **54.32/100** with strongest pillars **Balance sheet 10.00/10, Promoter 9.00/9, Quality 15.00/18** keeps the stock on the watchlist but not a high-conviction allocation.
- Screener quality metrics show **ROCE 65.1 %** and **ROE 48.4 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 5.0% / 16.0%**.
- Cached disclosure evidence includes: “ained focus to strengthen and optimize the balance sheet * Innovation = Oncology (Jemperli + Zejula) + New Respiratory (Nucala + Trelegy) + Adult Vaccines (Shingrix) Source: GSK Standalone reported data EBITDA ₹347cr Margin: 35.1% (+90 bps) Growth +5% Portfolio shift combined with sustained margin improvement 11 Consistent competitive performance & profit...” — `presentation_May_2026_8b1b5717-5cc7-45fd-afc7-042cbfca5680.txt`.

**Bear case**
- Weakest pillars are **Institutional flow 2.05/9, Valuation 3.74/13**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Stock is trading at 18.0 times its book value; The company has delivered a poor sales growth of 5.49% over past five years..

**Neutral synthesis**
- Neutral stance: use the call **HOLD** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹2,412 and range position is 14.9%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **HOLD** |
| Entry zone | ₹2,171–₹2,412 (stagger, do not chase) |
| Initial sizing in ₹1 Cr basket | **1-3%** |
| Stop / thesis break | ₹2,050 or if the weakest pillars (Institutional flow 2.05/9, Valuation 3.74/13) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹2,171 |

Execution: keep existing exposure or take only a starter cash position; require improvement in the weak pillars before moving to a full allocation.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_May_2026_8b1b5717-5cc7-45fd-afc7-042cbfca5680.pdf`
- `presentation_May_2026_8b1b5717-5cc7-45fd-afc7-042cbfca5680.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| Nucala | “ained focus to strengthen and optimize the balance sheet * Innovation = Oncology (Jemperli + Zejula) + New Respiratory (Nucala + Trelegy) + Adult Vaccines (Shingrix) Source: GSK Standalone reported data EBITDA ₹347cr Margin: 35.1% (+90 bps) Growth +5% Portfolio shift combined with sustained margin improvement 11 Consistent competitive performance & profit...” | `presentation_May_2026_8b1b5717-5cc7-45fd-afc7-042cbfca5680.txt` |
| launch | “adults. Multiple myeloma is the third most common blood cancer globally, with approximately 180,000 new cases a year.1 Launch plans will be announced at an appropriate time. About GSK India GlaxoSmithKline Pharmaceuticals Limited is a subsidiary of GSK plc, a science-led global healthcare company with a purpose to unite science, technology and talent to g...” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 19, 10, 33; Reserves: 1608, 1782, 2098; Total Liabilities: 3557, 4108, 4324; Investments: 813, 1118, 1392.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 582, 1290, 903; Net Cash Flow: 29, 475, 563; Free Cash Flow: 573, 1273, 849.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language, docs include operating KPI or margin evidence. Risk read: absence of a clear risk quote in the selected excerpts is not evidence that no risk exists.

## 12. Final call: BUY / HOLD / SELL

**Decision: HOLD.** Glaxosmithkline Pharmaceuticals Ltd. scores **54.32/100**. The strongest pillars are **Balance sheet 10.00/10, Promoter 9.00/9, Quality 15.00/18**, while the weakest are **Institutional flow 2.05/9, Valuation 3.74/13**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

This name is **cash-only** — no NSE futures contract is available in the batch metadata, so the user's preferred futures instrument is not on the table.

| Portfolio cell | View |
|---|---|
| Rating | **HOLD** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | Balance sheet 10.00/10, Promoter 9.00/9, Quality 15.00/18 |
| Key risk | Institutional flow 2.05/9, Valuation 3.74/13 |

FINAL TRANSACTION PROPOSAL: **HOLD**

## 13. Not F&O eligible — equity-only

Not F&O eligible — equity-only.

FINAL TRANSACTION PROPOSAL: **HOLD**
