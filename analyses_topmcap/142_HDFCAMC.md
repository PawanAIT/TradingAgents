# 142. HDFC Asset Management Company Ltd. (`HDFCAMC`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#92**  •  Output rank/file id: **142**  •  Composite score: **58.22/100**  •  Final call: **HOLD**  •  F&O eligible_

**Sector:** Financial Services  •  **Industry:** Asset Management Company
**Local sources:** `data/screener_pages/HDFCAMC.html` and `data/docs/HDFCAMC/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹2,652 | Market cap | ₹113,666 Cr |
| Stock P/E | 39.8 | P/B (calc.) | 12.33× |
| Book value | ₹ 215 | Dividend yield | 1.70 % |
| ROE | 32.9 % | ROCE | 42.9 % |
| 52w high / low | ₹ 2,967 / 2,206 | 52w range position | 58.6% |
| Promoter holding | 52.4% | FII / DII | 24.4% / 14.4% |
| F&O lot size | 300 | 1-lot contract / margin | ₹7.96 Lakh / ₹1.59 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/HDFCAMC.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#92** in the local next-250 interleaved batch manifest; market cap is **₹113,666 Cr**.
- **Composite score:** **58.22/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Balance sheet 10.00/10, Promoter 9.00/9.
- **Weakest pillars from `score_components`:** Valuation 2.20/13, Growth 3.84/22.
- **F&O implementation is available:** lot size 300 for MAY-26; one lot controls ₹7.96 Lakh and needs roughly ₹1.59 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 3.84 | 22 | Major drag on the composite score. |
| Quality | 9.00 | 18 | Adequate but needs evidence from latest results. |
| Valuation | 2.20 | 13 | Major drag on the composite score. |
| Balance sheet | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| Institutional flow | 6.18 | 9 | Adequate but needs evidence from latest results. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 8.00 | 9 | Strong pillar; supports inclusion / sizing. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **58.22** | **100** | **HOLD zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** 18.0%  •  **TTM:** 2.0%
- **Compounded profit growth:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** 26.0%  •  **TTM:** 16.0%
- **Stock price CAGR:** **10 Years:** —  •  **5 Years:** 14.0%  •  **3 Years:** 43.0%  •  **1 Year:** 18.0%
- **Return on equity:** **10 Years:** —  •  **5 Years:** —  •  **3 Years:** 32.0%  •  **Last Year:** 33.0%

**Read-through:** growth ranges were incomplete in the cached Screener page, so the Growth pillar is treated cautiously.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 1,052.00 | 901.00 | 16.8% | 968 → 1027 → 1075 → 1052 |
| Operating / financing profit | 845.00 | 730.00 | 15.8% | 773 → 801 → 876 → 845 |
| Margin % | 80.00 | 81.00 | -1.2% | 80 → 78 → 82 → 80 |
| Net profit | 623.00 | 638.00 | -2.4% | 748 → 718 → 769 → 623 |
| EPS | 14.53 | 14.93 | -2.7% | 17.47 → 16.79 → 17.96 → 14.53 |

Batch latest-quarter snapshot also records: Sales 1052.0, Operating Profit 845.0, OPM % 80.0, Net Profit 623.0, EPS in Rs 14.53.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company is almost debt free.
- Company has a good return on equity (ROE) track record: 3 Years ROE 31.7%
- Company has been maintaining a healthy dividend payout of 78.7%

**Cons**
- Stock is trading at 12.3 times its book value
- Promoter holding has decreased over last 3 years: -10.4%

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 52.44% | 52.42% | 52.38% | 52.37% | broadly flat |
| FIIs | 21.97% | 24.69% | 23.99% | 24.45% | rising |
| DIIs | 16.66% | 14.13% | 14.90% | 14.42% | falling |
| Public | 8.92% | 8.74% | 8.73% | 8.75% | falling |

Latest snapshot: Promoters **52.4%**, FIIs **24.4%**, DIIs **14.4%**, Public **8.8%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Financial Services / Asset Management Company**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `BAJAJHLDNG` | Bajaj Holdings & Investment Ltd. | Financial Services / Financial Services | ₹111,436 Cr | 62.47 |
| `CANBK` | Canara Bank | Financial Services / Financial Services | ₹117,211 Cr | 62.12 |
| `INDIANB` | Indian Bank | Financial Services / Financial Services | ₹109,670 Cr | 58.44 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **58.22/100** with strongest pillars **F&O tradeability 10.00/10, Balance sheet 10.00/10, Promoter 9.00/9** keeps the stock on the watchlist but not a high-conviction allocation.
- Screener quality metrics show **ROCE 42.9 %** and **ROE 32.9 %**, which support the Quality pillar if sustainable.
- Cached disclosure evidence includes: “ations also remains encouraging, with over 40% of SIP flows now coming from these markets. We now move to us. Overall QAAUM grew by 20% year -on-year to r each INR9.3 trillion, while equity -oriented AUM reached INR6 trillion. SIP and STP flows together stood at INR48.8 billion in March of 2026, growing by 33% year-on-year. Our total accounts crossed 30 m...” — `transcript_Apr_2026_988afa1b-34d6-46ed-a41c-541db589948e.txt`.

**Bear case**
- Weakest pillars are **Valuation 2.20/13, Growth 3.84/22**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Stock is trading at 12.3 times its book value; Promoter holding has decreased over last 3 years: -10.4%.

**Neutral synthesis**
- Neutral stance: use the call **HOLD** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹2,652 and range position is 58.6%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **HOLD** |
| Entry zone | ₹2,387–₹2,652 (stagger, do not chase) |
| Initial sizing in ₹1 Cr basket | **1-3%** |
| Stop / thesis break | ₹2,254 or if the weakest pillars (Valuation 2.20/13, Growth 3.84/22) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹2,387 |

Execution: keep existing exposure or take only a starter cash position; require improvement in the weak pillars before moving to a full allocation.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_Apr_2026_af251812-68f1-4cf3-91fa-005977d76050.pdf`
- `presentation_Apr_2026_af251812-68f1-4cf3-91fa-005977d76050.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`
- `transcript_Apr_2026_988afa1b-34d6-46ed-a41c-541db589948e.pdf`
- `transcript_Apr_2026_988afa1b-34d6-46ed-a41c-541db589948e.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| AUM | “ations also remains encouraging, with over 40% of SIP flows now coming from these markets. We now move to us. Overall QAAUM grew by 20% year -on-year to r each INR9.3 trillion, while equity -oriented AUM reached INR6 trillion. SIP and STP flows together stood at INR48.8 billion in March of 2026, growing by 33% year-on-year. Our total accounts crossed 30 m...” | `transcript_Apr_2026_988afa1b-34d6-46ed-a41c-541db589948e.txt` |
| AUM | “/a Q4 FY26 Earnings Presentation (For the Quarter ended March 31, 2026) 2 HDFC AMC at a Glance Our Platform ₹9,275 bn QAAUM2 ₹6,050 bn Equity-Oriented QAAUM2 ₹5,657 bn Actively managed Equity- Oriented QAAUM2 13.0% Market Share ₹1,758 bn Debt QAAUM2 12.9% Market Share ₹785 bn Liquid QAAUM2 10.9% Market Share 16.7 mm Unique Investors 30.2 mm Live Accounts...” | `presentation_Apr_2026_af251812-68f1-4cf3-91fa-005977d76050.txt` |
| AUM | “ations also remains encouraging, with over 40% of SIP flows now coming from these markets. We now move to us. Overall QAAUM grew by 20% year -on-year to r each INR9.3 trillion, while equity -oriented AUM reached INR6 trillion. SIP and STP flows together stood at INR48.8 billion in March of 2026, growing by 33% year-on-year. Our total accounts crossed 30 m...” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowings: 0, 0, 0; Reserves: 6968, 8023, 9015; Total Liabilities: 7554, 8751, 9991; Investments: 7156, 8255, 9362.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 1615, 2075, 2528; Net Cash Flow: 6, 2, -1; Free Cash Flow: 1596, 2030, 2506.

**Agent's doc-grounded read:** Positive read: cached management text contains growth / improvement language, docs include operating KPI or margin evidence. Risk read: docs also contain leverage / headwind language that needs monitoring.

## 12. Final call: BUY / HOLD / SELL

**Decision: HOLD.** HDFC Asset Management Company Ltd. scores **58.22/100**. The strongest pillars are **F&O tradeability 10.00/10, Balance sheet 10.00/10, Promoter 9.00/9**, while the weakest are **Valuation 2.20/13, Growth 3.84/22**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **HOLD** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Balance sheet 10.00/10, Promoter 9.00/9 |
| Key risk | Valuation 2.20/13, Growth 3.84/22 |

FINAL TRANSACTION PROPOSAL: **HOLD**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `HDFCAMC` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 300 / 300 |
| Last close used | ₹2,652 |
| Contract value at CMP | ₹7.96 Lakh |
| Est. initial margin (~20%) | ₹1.59 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 3 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.48 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹7.96 Lakh | ₹1.59 Lakh | ₹-238,680 | ₹-159,120 | ₹-79,560 | ₹79,560 | ₹159,120 | ₹238,680 |
| 2× | 2 | ₹15.91 Lakh | ₹3.18 Lakh | ₹-477,360 | ₹-318,240 | ₹-159,120 | ₹159,120 | ₹318,240 | ₹477,360 |
| 3× | 3 | ₹23.87 Lakh | ₹4.77 Lakh | ₹-716,040 | ₹-477,360 | ₹-238,680 | ₹238,680 | ₹477,360 | ₹716,040 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹7.96 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹1.59 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹1.59 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** cash or no incremental exposure; avoid naked futures until the weak pillars improve. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹7.96 Lakh with only ₹1.59 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **HOLD**
