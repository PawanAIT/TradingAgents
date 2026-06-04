# 182. Jubilant Foodworks Ltd. (`JUBLFOOD`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#132**  •  Output rank/file id: **182**  •  Composite score: **51.10/100**  •  Final call: **HOLD**  •  F&O eligible_

**Sector:** Consumer Services  •  **Industry:** Restaurants
**Local sources:** `data/screener_pages/JUBLFOOD.html` and `data/docs/JUBLFOOD/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹448 | Market cap | ₹29,611 Cr |
| Stock P/E | 89.5 | P/B (calc.) | 13.66× |
| Book value | ₹ 32.8 | Dividend yield | 0.27 % |
| ROE | 10.4 % | ROCE | 13.1 % |
| 52w high / low | ₹ 720 / 409 | 52w range position | 12.5% |
| Promoter holding | 40.3% | FII / DII | 17.3% / 36.4% |
| F&O lot size | 1250 | 1-lot contract / margin | ₹5.60 Lakh / ₹1.12 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/JUBLFOOD.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#132** in the local next-250 interleaved batch manifest; market cap is **₹29,611 Cr**.
- **Composite score:** **51.10/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 8.16/9.
- **Weakest pillars from `score_components`:** Valuation 0.77/13, Momentum / consistency 1.52/9.
- **F&O implementation is available:** lot size 1250 for MAY-26; one lot controls ₹5.60 Lakh and needs roughly ₹1.12 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 10.27 | 22 | Weak / mixed; diligence focus. |
| Quality | 4.38 | 18 | Major drag on the composite score. |
| Valuation | 0.77 | 13 | Major drag on the composite score. |
| Balance sheet | 7.00 | 10 | Adequate but needs evidence from latest results. |
| Institutional flow | 8.16 | 9 | Strong pillar; supports inclusion / sizing. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 1.52 | 9 | Major drag on the composite score. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **51.10** | **100** | **HOLD zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** 15.0%  •  **5 Years:** 16.0%  •  **3 Years:** 23.0%  •  **TTM:** 20.0%
- **Compounded profit growth:** **10 Years:** 7.0%  •  **5 Years:** -6.0%  •  **3 Years:** -20.0%  •  **TTM:** 44.0%
- **Stock price CAGR:** **10 Years:** 14.0%  •  **5 Years:** -4.0%  •  **3 Years:** -1.0%  •  **1 Year:** -36.0%
- **Return on equity:** **10 Years:** 18.0%  •  **5 Years:** 17.0%  •  **3 Years:** 14.0%  •  **Last Year:** 10.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **16.0% / -6.0%**, with TTM profit growth at **44.0%**. This is the core growth evidence behind the **Growth 10.27/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Dec 2025**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 2,437.00 | 2,151.00 | 13.3% | 2103 → 2261 → 2340 → 2437 |
| Operating / financing profit | 482.00 | 402.00 | 19.9% | 389 → 438 → 476 → 482 |
| Margin % | 20.00 | 19.00 | 5.3% | 18 → 19 → 20 → 20 |
| Net profit | 73.00 | 43.00 | 69.8% | 49 → 94 → 195 → 73 |
| EPS | 1.07 | 0.65 | 64.6% | 0.73 → 1.39 → 2.82 → 1.07 |

Batch latest-quarter snapshot also records: Sales 2437.0, Operating Profit 482.0, OPM % 20.0, Net Profit 73.0, EPS in Rs 1.07.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company has been maintaining a healthy dividend payout of 26.6%

**Cons**
- Stock is trading at 13.6 times its book value
- Company has a low return on equity of 13.7% over last 3 years.

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 40.27% | 40.27% | 40.27% | 40.27% | broadly flat |
| FIIs | 21.05% | 20.11% | 18.59% | 17.29% | falling |
| DIIs | 32.32% | 33.06% | 34.79% | 36.38% | rising |
| Government | 0.20% | 0.20% | 0.20% | 0.20% | broadly flat |
| Public | 5.83% | 6.03% | 5.83% | 5.54% | falling |
| Others | 0.33% | 0.36% | 0.33% | 0.33% | broadly flat |

Latest snapshot: Promoters **40.3%**, FIIs **17.3%**, DIIs **36.4%**, Public **5.5%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Consumer Services / Restaurants**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `ITCHOTELS` | ITC Hotels Ltd. | Consumer Services / Consumer Services | ₹32,259 Cr | 31.08 |
| `IRCTC` | Indian Railway Catering And Tourism Corporation Ltd. | Consumer Services / Consumer Services | ₹42,868 Cr | 38.46 |
| `VMM` | Vishal Mega Mart Ltd. | Consumer Services / Consumer Services | ₹55,752 Cr | 62.36 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **51.10/100** with strongest pillars **F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 8.16/9** keeps the stock on the watchlist but not a high-conviction allocation.
- Screener quality metrics show **ROCE 13.1 %** and **ROE 10.4 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 16.0% / -6.0%**.
- Cached disclosure evidence includes: “-digit year -on-year growth, and the EBITDA margin improved by 109 basis points compared to the same period last year. Domino's India achieved positive LFL growth for the eighth quarter in a row. Popeyes also saw an impressive double-digit LFL growth indicating strong brand acceptance and high customer repeats. The Turkey business continued to give positi...” — `transcript_Feb_2026_d1f306f5-d6e3-4d1c-a5d6-74defb302b26.txt`.

**Bear case**
- Weakest pillars are **Valuation 0.77/13, Momentum / consistency 1.52/9**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Stock is trading at 13.6 times its book value; Company has a low return on equity of 13.7% over last 3 years..
- Valuation is demanding: cached Screener P/E is **89.5** and calculated P/B is **13.66×**.

**Neutral synthesis**
- Neutral stance: use the call **HOLD** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹448 and range position is 12.5%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **HOLD** |
| Entry zone | ₹403–₹448 (stagger, do not chase) |
| Initial sizing in ₹1 Cr basket | **1-3%** |
| Stop / thesis break | ₹381 or if the weakest pillars (Valuation 0.77/13, Momentum / consistency 1.52/9) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹403 |

Execution: keep existing exposure or take only a starter cash position; require improvement in the weak pillars before moving to a full allocation.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_Feb_2026_653116a4-5089-49e9-a7d4-56a0587e3f04.pdf`
- `presentation_Feb_2026_653116a4-5089-49e9-a7d4-56a0587e3f04.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`
- `transcript_Feb_2026_d1f306f5-d6e3-4d1c-a5d6-74defb302b26.pdf`
- `transcript_Feb_2026_d1f306f5-d6e3-4d1c-a5d6-74defb302b26.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| Domino | “-digit year -on-year growth, and the EBITDA margin improved by 109 basis points compared to the same period last year. Domino's India achieved positive LFL growth for the eighth quarter in a row. Popeyes also saw an impressive double-digit LFL growth indicating strong brand acceptance and high customer repeats. The Turkey business continued to give positi...” | `transcript_Feb_2026_d1f306f5-d6e3-4d1c-a5d6-74defb302b26.txt` |
| Domino | “973Total India 2,396 73 32 27 2,528Total Total Stores 3,272 73 2732 190 Popeyes Dunkin’Hong’s Kitchen COFFY Total 3,594 Domino’s Popeyes Dunkin’Hong’s Kitchen COFFY Total 334 114 ~3,600 Stores worldwide across 600+ cities Domino’s 3 GDP per capita ($) Total QSR stores (A) Stores per mn urban population (A/B) Leader Leader store count 86k ~370,000 1,284 21...” | `presentation_Feb_2026_653116a4-5089-49e9-a7d4-56a0587e3f04.txt` |
| numeric excerpt | “JFL/NSE-BSE/2026-27/05 April 28, 2026 BSE Limited P.J. Towers, Dalal Street Mumbai – 400001 Scrip Code: 533155 National Stock Exchange of India Limited Exchange Plaza, Bandra Kurla Complex Bandra(E), Mumbai – 400051 Symbol: JUBLFOOD Dear Sir/Madam, Sub: Intimation of Board Meeting dated May 20, 2026 Pursuant to Regulation 29 of SEBI (Listing Obligat” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 4207, 4372, 4564; Reserves: 2039, 1971, 2036; Total Liabilities: 8038, 8404, 8778; Investments: 308, 176, 111.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 1026, 1010, 1668; Net Cash Flow: 5, 102, -32; Free Cash Flow: 188, 162, 797.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language, docs include operating KPI or margin evidence. Risk read: absence of a clear risk quote in the selected excerpts is not evidence that no risk exists.

## 12. Final call: BUY / HOLD / SELL

**Decision: HOLD.** Jubilant Foodworks Ltd. scores **51.10/100**. The strongest pillars are **F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 8.16/9**, while the weakest are **Valuation 0.77/13, Momentum / consistency 1.52/9**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **HOLD** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Promoter 9.00/9, Institutional flow 8.16/9 |
| Key risk | Valuation 0.77/13, Momentum / consistency 1.52/9 |

FINAL TRANSACTION PROPOSAL: **HOLD**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `JUBLFOOD` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 1250 / 1250 |
| Last close used | ₹448 |
| Contract value at CMP | ₹5.60 Lakh |
| Est. initial margin (~20%) | ₹1.12 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 4 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.34 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹5.60 Lakh | ₹1.12 Lakh | ₹-168,000 | ₹-112,000 | ₹-56,000 | ₹56,000 | ₹112,000 | ₹168,000 |
| 2× | 2 | ₹11.20 Lakh | ₹2.24 Lakh | ₹-336,000 | ₹-224,000 | ₹-112,000 | ₹112,000 | ₹224,000 | ₹336,000 |
| 3× | 3 | ₹16.80 Lakh | ₹3.36 Lakh | ₹-504,000 | ₹-336,000 | ₹-168,000 | ₹168,000 | ₹336,000 | ₹504,000 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹5.60 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹1.12 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹1.12 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** cash or no incremental exposure; avoid naked futures until the weak pillars improve. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹5.60 Lakh with only ₹1.12 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **HOLD**
