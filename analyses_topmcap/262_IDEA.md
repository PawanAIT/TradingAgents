# 262. Vodafone Idea Ltd. (`IDEA`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#212**  •  Output rank/file id: **262**  •  Composite score: **32.84/100**  •  Final call: **SELL**  •  F&O eligible_

**Sector:** Telecommunication  •  **Industry:** Telecom - Cellular & Fixed line services
**Local sources:** `data/screener_pages/IDEA.html` and `data/docs/IDEA/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹12.80 | Market cap | ₹139,004 Cr |
| Stock P/E | — | P/B (calc.) | —× |
| Book value | ₹ -7.61 | Dividend yield | 0.00 % |
| ROE | % | ROCE | -1.93 % |
| 52w high / low | ₹ 13.0 / 6.12 | 52w range position | 97.1% |
| Promoter holding | 25.6% | FII / DII | 5.6% / 6.2% |
| F&O lot size | 71475 | 1-lot contract / margin | ₹9.15 Lakh / ₹1.83 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/IDEA.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#212** in the local next-250 interleaved batch manifest; market cap is **₹139,004 Cr**.
- **Composite score:** **32.84/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Momentum / consistency 8.36/9, Balance sheet 5.00/10.
- **Weakest pillars from `score_components`:** Valuation 0.00/13, Quality 0.00/18.
- **F&O implementation is available:** lot size 71475 for MAY-26; one lot controls ₹9.15 Lakh and needs roughly ₹1.83 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 3.52 | 22 | Major drag on the composite score. |
| Quality | 0.00 | 18 | Major drag on the composite score. |
| Valuation | 0.00 | 13 | Major drag on the composite score. |
| Balance sheet | 5.00 | 10 | Adequate but needs evidence from latest results. |
| Institutional flow | 1.96 | 9 | Major drag on the composite score. |
| Promoter | 4.00 | 9 | Weak / mixed; diligence focus. |
| Momentum / consistency | 8.36 | 9 | Strong pillar; supports inclusion / sizing. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **32.84** | **100** | **SELL zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** 3.0%  •  **5 Years:** -1.0%  •  **3 Years:** 4.0%  •  **TTM:** 3.0%
- **Compounded profit growth:** **10 Years:** —  •  **5 Years:** 6.0%  •  **3 Years:** 1.0%  •  **TTM:** 8.0%
- **Stock price CAGR:** **10 Years:** -15.0%  •  **5 Years:** 8.0%  •  **3 Years:** 22.0%  •  **1 Year:** 85.0%
- **Return on equity:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** —  •  **Last Year:** —

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **-1.0% / 6.0%**, with TTM profit growth at **8.0%**. This is the core growth evidence behind the **Growth 3.52/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Dec 2025**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 11,323.00 | 11,117.00 | 1.9% | 11014 → 11022 → 11195 → 11323 |
| Operating / financing profit | 4,817.00 | 4,712.00 | 2.2% | 4660 → 4612 → 4684 → 4817 |
| Margin % | 43.00 | 42.00 | 2.4% | 42 → 42 → 42 → 43 |
| Net profit | -5,286.00 | -6,609.00 | 20.0% | -7166 → -6608 → -5524 → -5286 |
| EPS | -0.49 | -0.95 | 48.4% | -1.00 → -0.61 → -0.51 → -0.49 |

Batch latest-quarter snapshot also records: Sales 11323.0, Operating Profit 4817.0, OPM % 43.0, Net Profit -5286.0, EPS in Rs -0.49.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- _None flagged in the cached Screener page._

**Cons**
- Company has low interest coverage ratio.
- The company has delivered a poor sales growth of -0.62% over past five years.
- Promoter holding has decreased over last 3 years: -24.7%

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 25.57% | 25.57% | 25.57% | 25.64% | rising |
| FIIs | 5.98% | 5.99% | 5.99% | 5.56% | falling |
| DIIs | 4.14% | 4.74% | 5.59% | 6.19% | rising |
| Government | 49.02% | 49.02% | 49.02% | 49.02% | broadly flat |
| Public | 15.28% | 14.69% | 13.83% | 13.57% | falling |

Latest snapshot: Promoters **25.6%**, FIIs **5.6%**, DIIs **6.2%**, Public **13.6%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Telecommunication / Telecom - Cellular & Fixed line services**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `INDUSTOWER` | Indus Towers Ltd. | Telecommunication / Telecommunication | ₹109,022 Cr | 67.84 |
| `TATACOMM` | Tata Communications Ltd. | Telecommunication / Telecommunication | ₹44,396 Cr | 39.86 |
| `BHARTIHEXA` | Bharti Hexacom Ltd. | Telecommunication / Telecommunication | ₹0 Cr | 17.48 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **32.84/100** with strongest pillars **F&O tradeability 10.00/10, Momentum / consistency 8.36/9, Balance sheet 5.00/10** is not enough to offset the weak score; it remains a watchlist-only name.
- Screener quality metrics show **ROCE -1.93 %** and **ROE %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR -1.0% / 6.0%**.
- Cached disclosure evidence includes: “remental Population Coverage +43% Incremental Data Capacity +22% Increase in avg data speeds (vs Mar’24) 43 Cities with 5G C2 – Vodafone Idea Internal consistent & right investment helping to stem the customer loss INVESTMENT POST FPO Cumulative Subs Loss 13.2 Mn Cumulative Subs Loss 14.4 Mn Cumulative Subs Loss 5.3 Mn h o w h a s t h e i n v e s t m e n...” — `presentation_Jan_2026_e3731301-b329-4ca4-a779-bc7b830c1f76.txt`.

**Bear case**
- Weakest pillars are **Valuation 0.00/13, Quality 0.00/18**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Company has low interest coverage ratio.; The company has delivered a poor sales growth of -0.62% over past five years..
- Latest parsed net profit is negative (**-5,286.00**), so this is not a clean compounding setup.

**Neutral synthesis**
- Neutral stance: use the call **SELL** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹12.80 and range position is 97.1%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **SELL** |
| Entry zone | ₹9.60–₹12.80 (only a deep-value/watchlist level; no fresh buy now) |
| Initial sizing in ₹1 Cr basket | **0% fresh allocation** |
| Stop / thesis break | ₹11.26 or if the weakest pillars (Valuation 0.00/13, Quality 0.00/18) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹11.52 |

Execution: no fresh cash allocation. Existing holders should reduce/exit on strength unless the next disclosure cycle repairs the scorecard.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_Jan_2026_e3731301-b329-4ca4-a779-bc7b830c1f76.pdf`
- `presentation_Jan_2026_e3731301-b329-4ca4-a779-bc7b830c1f76.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| 5G | “remental Population Coverage +43% Incremental Data Capacity +22% Increase in avg data speeds (vs Mar’24) 43 Cities with 5G C2 – Vodafone Idea Internal consistent & right investment helping to stem the customer loss INVESTMENT POST FPO Cumulative Subs Loss 13.2 Mn Cumulative Subs Loss 14.4 Mn Cumulative Subs Loss 5.3 Mn h o w h a s t h e i n v e s t m e n...” | `presentation_Jan_2026_e3731301-b329-4ca4-a779-bc7b830c1f76.txt` |
| numeric excerpt | “12 May 2026 National Stock Exchange of India Limited “Exchange Plaza”, Bandra - Kurla Complex, Bandra (E), Mumbai – 400 051 BSE Limited Phiroze Jeejeebhoy Towers, Dalal Street, Mumbai – 400 001 Dear Sirs, Sub: Intimation under Regulation 29(1) of Securities and Exchange” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 243809, 233229, 233242; Reserves: -154287, -141713, -190803; Total Liabilities: 184997, 197855, 188548; Investments: 0, 0, 226.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 18869, 20826, 9291; Net Cash Flow: -1224, -61, 89; Free Cash Flow: 13332, 19296, -931.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language. Risk read: docs also contain leverage / headwind language that needs monitoring.

## 12. Final call: BUY / HOLD / SELL

**Decision: SELL.** Vodafone Idea Ltd. scores **32.84/100**. The strongest pillars are **F&O tradeability 10.00/10, Momentum / consistency 8.36/9, Balance sheet 5.00/10**, while the weakest are **Valuation 0.00/13, Quality 0.00/18**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **SELL** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Momentum / consistency 8.36/9, Balance sheet 5.00/10 |
| Key risk | Valuation 0.00/13, Quality 0.00/18 |

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `IDEA` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 71475 / 71475 |
| Last close used | ₹12.80 |
| Contract value at CMP | ₹9.15 Lakh |
| Est. initial margin (~20%) | ₹1.83 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 2 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.55 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹9.15 Lakh | ₹1.83 Lakh | ₹-274,464 | ₹-182,976 | ₹-91,488 | ₹91,488 | ₹182,976 | ₹274,464 |
| 2× | 2 | ₹18.30 Lakh | ₹3.66 Lakh | ₹-548,928 | ₹-365,952 | ₹-182,976 | ₹182,976 | ₹365,952 | ₹548,928 |
| 3× | 3 | ₹27.45 Lakh | ₹5.49 Lakh | ₹-823,392 | ₹-548,928 | ₹-274,464 | ₹274,464 | ₹548,928 | ₹823,392 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹9.15 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹1.83 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹1.83 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** avoid futures; if already exposed, use the contract only to reduce/hedge, not to add risk. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹9.15 Lakh with only ₹1.83 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **SELL**
