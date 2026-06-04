# 62. Polycab India Ltd. (`POLYCAB`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#12**  •  Output rank/file id: **62**  •  Composite score: **76.53/100**  •  Final call: **BUY**  •  F&O eligible_

**Sector:** Capital Goods  •  **Industry:** Cables - Electricals
**Local sources:** `data/screener_pages/POLYCAB.html` and `data/docs/POLYCAB/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹8,888 | Market cap | ₹133,775 Cr |
| Stock P/E | 50.1 | P/B (calc.) | 11.14× |
| Book value | ₹ 798 | Dividend yield | 0.39 % |
| ROE | 24.5 % | ROCE | 34.3 % |
| 52w high / low | ₹ 9,264 / 5,760 | 52w range position | 89.3% |
| Promoter holding | 61.5% | FII / DII | 18.2% / 8.0% |
| F&O lot size | 125 | 1-lot contract / margin | ₹11.11 Lakh / ₹2.22 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/POLYCAB.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#12** in the local next-250 interleaved batch manifest; market cap is **₹133,775 Cr**.
- **Composite score:** **76.53/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Promoter 9.00/9, Momentum / consistency 9.00/9.
- **Weakest pillars from `score_components`:** Valuation 3.88/13, Institutional flow 4.36/9.
- **F&O implementation is available:** lot size 125 for MAY-26; one lot controls ₹11.11 Lakh and needs roughly ₹2.22 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 19.87 | 22 | Strong pillar; supports inclusion / sizing. |
| Quality | 14.82 | 18 | Strong pillar; supports inclusion / sizing. |
| Valuation | 3.88 | 13 | Weak / mixed; diligence focus. |
| Balance sheet | 5.60 | 10 | Adequate but needs evidence from latest results. |
| Institutional flow | 4.36 | 9 | Weak / mixed; diligence focus. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **76.53** | **100** | **BUY zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** 19.0%  •  **5 Years:** 27.0%  •  **3 Years:** 27.0%  •  **TTM:** 29.0%
- **Compounded profit growth:** **10 Years:** 31.0%  •  **5 Years:** 25.0%  •  **3 Years:** 30.0%  •  **TTM:** 38.0%
- **Stock price CAGR:** **10 Years:** —  •  **5 Years:** 41.0%  •  **3 Years:** 38.0%  •  **1 Year:** 48.0%
- **Return on equity:** **10 Years:** 21.0%  •  **5 Years:** 22.0%  •  **3 Years:** 23.0%  •  **Last Year:** 24.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **27.0% / 25.0%**, with TTM profit growth at **38.0%**. This is the core growth evidence behind the **Growth 19.87/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 8,864.00 | 6,986.00 | 26.9% | 5906 → 6477 → 7636 → 8864 |
| Operating / financing profit | 1,161.00 | 1,025.00 | 13.3% | 858 → 1021 → 966 → 1161 |
| Margin % | 13.00 | 15.00 | -13.3% | 15 → 16 → 13 → 13 |
| Net profit | 786.00 | 734.00 | 7.1% | 600 → 693 → 630 → 786 |
| EPS | 51.33 | 48.31 | 6.3% | 39.34 → 45.54 → 41.30 → 51.33 |

Batch latest-quarter snapshot also records: Sales 8864.0, Operating Profit 1161.0, OPM % 13.0, Net Profit 786.0, EPS in Rs 51.33.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company is almost debt free.
- Company is expected to give good quarter
- Company has delivered good profit growth of 25.2% CAGR over last 5 years
- Company has been maintaining a healthy dividend payout of 25.9%
- Company's median sales growth is 20.5% of last 10 years

**Cons**
- Stock is trading at 11.1 times its book value
- Promoter holding has decreased over last 3 years: -4.70%

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 63.01% | 61.53% | 61.50% | 61.50% | falling |
| FIIs | 11.45% | 13.96% | 14.82% | 18.21% | rising |
| DIIs | 11.61% | 11.70% | 11.13% | 7.95% | falling |
| Public | 13.94% | 12.83% | 12.54% | 12.33% | falling |

Latest snapshot: Promoters **61.5%**, FIIs **18.2%**, DIIs **8.0%**, Public **12.3%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Capital Goods / Cables - Electricals**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `ABB` | ABB India Ltd. | Capital Goods / Capital Goods | ₹133,572 Cr | 44.06 |
| `CGPOWER` | CG Power and Industrial Solutions Ltd. | Capital Goods / Capital Goods | ₹133,445 Cr | 79.89 |
| `BHEL` | Bharat Heavy Electricals Ltd. | Capital Goods / Capital Goods | ₹140,641 Cr | 53.90 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **76.53/100** with strongest pillars **F&O tradeability 10.00/10, Promoter 9.00/9, Momentum / consistency 9.00/9** supports a candidate allocation in the next-250 screen.
- Screener quality metrics show **ROCE 34.3 %** and **ROE 24.5 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 27.0% / 25.0%**.
- Cached disclosure evidence includes: “olidated revenue growing 27% year-on-year, driven by robust momentum in both cables and wires as well as FMEG segments. EBITDA for the quarter increased by 13% year-on-year with margins at 13.1% despite multiple industry headwinds and softer trade sentiment amid the ongoing Middle East escalation. At the profit level, the company delivered its highest eve...” — `transcript_May_2026_f66f17ac-c40f-4309-afca-3e66af0956a0.txt`.

**Bear case**
- Weakest pillars are **Valuation 3.88/13, Institutional flow 4.36/9**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Stock is trading at 11.1 times its book value; Promoter holding has decreased over last 3 years: -4.70%.
- Valuation is demanding: cached Screener P/E is **50.1** and calculated P/B is **11.14×**.

**Neutral synthesis**
- Neutral stance: use the call **BUY** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹8,888 and range position is 89.3%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **BUY** |
| Entry zone | ₹8,266–₹9,066 (stagger, do not chase) |
| Initial sizing in ₹1 Cr basket | **4-6%** |
| Stop / thesis break | ₹7,555 or if the weakest pillars (Valuation 3.88/13, Institutional flow 4.36/9) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹7,999 |

Execution: buy 50% of intended cash size near the entry zone, add 25% on a 5-7% pullback, and reserve 25% for post-result confirmation.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_May_2026_0f586954-cf4c-4a5c-b179-8fb4a3cf55a9.pdf`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`
- `transcript_May_2026_f66f17ac-c40f-4309-afca-3e66af0956a0.pdf`
- `transcript_May_2026_f66f17ac-c40f-4309-afca-3e66af0956a0.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| EBITDA | “olidated revenue growing 27% year-on-year, driven by robust momentum in both cables and wires as well as FMEG segments. EBITDA for the quarter increased by 13% year-on-year with margins at 13.1% despite multiple industry headwinds and softer trade sentiment amid the ongoing Middle East escalation. At the profit level, the company delivered its highest eve...” | `transcript_May_2026_f66f17ac-c40f-4309-afca-3e66af0956a0.txt` |
| EBITDA | “olidated revenue growing 27% year-on-year, driven by robust momentum in both cables and wires as well as FMEG segments. EBITDA for the quarter increased by 13% year-on-year with margins at 13.1% despite multiple industry headwinds and softer trade sentiment amid the ongoing Middle East escalation. At the profit level, the company delivered its highest eve...” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 161, 202, 236; Reserves: 8037, 9675, 11858; Total Liabilities: 12066, 13749, 20476; Investments: 1822, 1749, 3405.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 1296, 1809, 3811; Net Cash Flow: 157, -59, 162; Free Cash Flow: 438, 853, 2340.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language, docs include operating KPI or margin evidence. Risk read: docs also contain leverage / headwind language that needs monitoring.

## 12. Final call: BUY / HOLD / SELL

**Decision: BUY.** Polycab India Ltd. scores **76.53/100**. The strongest pillars are **F&O tradeability 10.00/10, Promoter 9.00/9, Momentum / consistency 9.00/9**, while the weakest are **Valuation 3.88/13, Institutional flow 4.36/9**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **BUY** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Promoter 9.00/9, Momentum / consistency 9.00/9 |
| Key risk | Valuation 3.88/13, Institutional flow 4.36/9 |

FINAL TRANSACTION PROPOSAL: **BUY**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `POLYCAB` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 125 / 125 |
| Last close used | ₹8,888 |
| Contract value at CMP | ₹11.11 Lakh |
| Est. initial margin (~20%) | ₹2.22 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 2 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.67 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹11.11 Lakh | ₹2.22 Lakh | ₹-333,300 | ₹-222,200 | ₹-111,100 | ₹111,100 | ₹222,200 | ₹333,300 |
| 2× | 2 | ₹22.22 Lakh | ₹4.44 Lakh | ₹-666,600 | ₹-444,400 | ₹-222,200 | ₹222,200 | ₹444,400 | ₹666,600 |
| 3× | 3 | ₹33.33 Lakh | ₹6.67 Lakh | ₹-999,900 | ₹-666,600 | ₹-333,300 | ₹333,300 | ₹666,600 | ₹999,900 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹11.11 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹2.22 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹2.22 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** cash core with an optional one-lot futures overlay only around catalysts/results. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹11.11 Lakh with only ₹2.22 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **BUY**
