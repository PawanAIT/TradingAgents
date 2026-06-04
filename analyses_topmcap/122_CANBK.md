# 122. Canara Bank (`CANBK`) — Next-250 deep dive

_Next-250 score rank in batch manifest: **#72**  •  Output rank/file id: **122**  •  Composite score: **62.12/100**  •  Final call: **HOLD**  •  F&O eligible_

**Sector:** Financial Services  •  **Industry:** Public Sector Bank
**Local sources:** `data/screener_pages/CANBK.html` and `data/docs/CANBK/` (no network used).

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Current price | ₹129 | Market cap | ₹117,211 Cr |
| Stock P/E | 5.95 | P/B (calc.) | 0.99× |
| Book value | ₹ 130 | Dividend yield | 3.25 % |
| ROE | 17.7 % | ROCE | 6.51 % |
| 52w high / low | ₹ 163 / 104 | 52w range position | 42.4% |
| Promoter holding | 62.9% | FII / DII | 14.2% / 10.9% |
| F&O lot size | 6750 | 1-lot contract / margin | ₹8.71 Lakh / ₹1.74 Lakh |

Source: cached Screener HTML top-ratios in `data/screener_pages/CANBK.html` plus the batch row fields from `data\next250_batches\batch_12.json`.

## 2. Why this stock made the top-N

- **Market-cap universe rank:** this row is rank **#72** in the local next-250 interleaved batch manifest; market cap is **₹117,211 Cr**.
- **Composite score:** **62.12/100** across 8 pillars.
- **Strongest pillars from `score_components`:** F&O tradeability 10.00/10, Promoter 9.00/9, Valuation 12.25/13.
- **Weakest pillars from `score_components`:** Balance sheet 0.00/10, Quality 4.18/18.
- **F&O implementation is available:** lot size 6750 for MAY-26; one lot controls ₹8.71 Lakh and needs roughly ₹1.74 Lakh initial margin.

## 3. Quality scorecard (component breakdown)

| Component | Score | Out of | Interpretation |
|---|---:|---:|---|
| Growth | 14.08 | 22 | Adequate but needs evidence from latest results. |
| Quality | 4.18 | 18 | Major drag on the composite score. |
| Valuation | 12.25 | 13 | Strong pillar; supports inclusion / sizing. |
| Balance sheet | 0.00 | 10 | Major drag on the composite score. |
| Institutional flow | 4.19 | 9 | Weak / mixed; diligence focus. |
| Promoter | 9.00 | 9 | Strong pillar; supports inclusion / sizing. |
| Momentum / consistency | 8.42 | 9 | Strong pillar; supports inclusion / sizing. |
| F&O tradeability | 10.00 | 10 | Strong pillar; supports inclusion / sizing. |
| **Total** | **62.12** | **100** | **HOLD zone under the local score-to-call mapping.** |

## 4. Growth profile

- **Compounded sales growth:** **10 Years:** 11.0%  •  **5 Years:** 12.0%  •  **3 Years:** 14.0%  •  **TTM:** 4.0%
- **Compounded profit growth:** **10 Years:** 25.0%  •  **5 Years:** 47.0%  •  **3 Years:** 22.0%  •  **TTM:** 12.0%
- **Stock price CAGR:** **10 Years:** 14.0%  •  **5 Years:** 34.0%  •  **3 Years:** 30.0%  •  **1 Year:** 23.0%
- **Return on equity:** **10 Years:** 11.0%  •  **5 Years:** 16.0%  •  **3 Years:** 18.0%  •  **Last Year:** 18.0%

**Read-through:** the cached Screener ranges table shows 5-year sales/profit CAGRs of **12.0% / 47.0%**, with TTM profit growth at **12.0%**. This is the core growth evidence behind the **Growth 14.08/22** pillar.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Metric | Latest | YoY/seq base | Change | Last 4-quarter trend |
|---|---:|---:|---:|---|
| Sales / revenue | 31,839.00 | 31,496.00 | 1.1% | 31523 → 32072 → 30938 → 31839 |
| Operating / financing profit | 944.00 | -2,185.00 | 143.2% | -3610 → -3591 → 4227 → 944 |
| Margin % | 3.00 | -7.00 | 142.9% | -11 → -11 → 14 → 3 |
| Net profit | 4,575.00 | 5,111.00 | -10.5% | 3233 → 4896 → 5174 → 4575 |
| EPS | 5.04 | 5.59 | -9.8% | 3.52 → 5.35 → 5.79 → 5.04 |

Batch latest-quarter snapshot also records: Net Profit 4575.0, EPS in Rs 5.04.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Stock is trading at 1.00 times its book value
- Stock is providing a good dividend yield of 3.25%.
- Company has delivered good profit growth of 47.1% CAGR over last 5 years
- Company has been maintaining a healthy dividend payout of 20.4%

**Cons**
- Company has low interest coverage ratio.
- Contingent liabilities of Rs.4,07,369 Cr.
- Company might be capitalizing the interest cost
- Working capital days have increased from 270 days to 431 days

## 7. Shareholding pattern + 4-quarter trend

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 | Latest read |
|---|---:|---:|---:|---:|---|
| Promoters | 62.93% | 62.93% | 62.93% | 62.93% | broadly flat |
| FIIs | 11.38% | 11.89% | 14.61% | 14.24% | rising |
| DIIs | 11.41% | 12.23% | 10.47% | 10.91% | falling |
| Public | 14.27% | 12.92% | 11.98% | 11.93% | falling |

Latest snapshot: Promoters **62.9%**, FIIs **14.2%**, DIIs **10.9%**, Public **11.9%** for **Mar 2026**.

## 8. Sector context + closest 3 listed peers

- Screener classification: **Financial Services / Public Sector Bank**.
- Closest local-cache listed peers by same industry first, then same sector / similar market cap:

| Peer | Name | Sector / industry | Mcap | Score |
|---|---|---|---:|---:|
| `PNB` | Punjab National Bank | Financial Services / Financial Services | ₹118,090 Cr | 52.36 |
| `GROWW` | Billionbrains Garage Ventures Ltd. | Financial Services / Financial Services | ₹118,194 Cr | 34.00 |
| `HDFCAMC` | HDFC Asset Management Company Ltd. | Financial Services / Financial Services | ₹113,666 Cr | 58.22 |

Peer source: local ranked-universe cache; no live peer page was fetched during this batch run.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score **62.12/100** with strongest pillars **F&O tradeability 10.00/10, Promoter 9.00/9, Valuation 12.25/13** keeps the stock on the watchlist but not a high-conviction allocation.
- Screener quality metrics show **ROCE 6.51 %** and **ROE 17.7 %**, which support the Quality pillar if sustainable.
- Growth table supports the thesis with **5y sales/profit CAGR 12.0% / 47.0%**.
- Cached disclosure evidence includes: “.05 21.01 22.55 21.48 20.15 21.15 Book Value (In ₹) 97.28 97.28 102.33 102.33 106.55 106.55 111.87 111.87 114.05 114.05 NIM 2.73 2.80 2.55 2.55 2.50 2.52 2.45 2.50 2.54 2.51 Page 22 5.28 5.27 5.21 5.18 5.09 Mar'25 Jun'25 Sep'25 Dec'25 Mar'26 Cost Of Funds(%) 7.65 7.43 7.34 7.29 7.22 Mar'25 Jun'25 Sep'25 Dec'25 Mar'26 Yield on Funds(%) 6.96 6.88 6.90 6.88...” — `presentation_May_2026_affb4bee-b876-4127-b8c7-d177c1b68b9e.txt`.

**Bear case**
- Weakest pillars are **Balance sheet 0.00/10, Quality 4.18/18**; these determine whether the score translates into actual portfolio sizing.
- Screener cons include: Company has low interest coverage ratio.; Contingent liabilities of Rs.4,07,369 Cr..

**Neutral synthesis**
- Neutral stance: use the call **HOLD** mechanically from the score, but require next-quarter confirmation of the weak pillars before increasing exposure.
- Entry timing: current price is ₹129 and range position is 42.4%; chase less aggressively if the stock is near the top of its 52-week band.

## 10. Trader proposal — CASH leg

| Trade cell | Cash-equity plan |
|---|---|
| Final action | **HOLD** |
| Entry zone | ₹116–₹129 (stagger, do not chase) |
| Initial sizing in ₹1 Cr basket | **1-3%** |
| Stop / thesis break | ₹110 or if the weakest pillars (Balance sheet 0.00/10, Quality 4.18/18) deteriorate further |
| Add trigger | Add only after latest-quarter delivery improves and price holds above the entry zone; indicative pullback level ₹116 |

Execution: keep existing exposure or take only a starter cash position; require improvement in the weak pillars before moving to a full allocation.

## 11. Deep dive: latest concall + investor presentation

**Documents available in local cache:**
- `INDEX.md`
- `presentation_May_2026_affb4bee-b876-4127-b8c7-d177c1b68b9e.pdf`
- `presentation_May_2026_affb4bee-b876-4127-b8c7-d177c1b68b9e.txt`
- `quarterly_AnnPdfOpen.aspx`
- `quarterly_AnnPdfOpen.txt`

| Evidence theme | Cached-text excerpt | File |
|---|---|---|
| NIM | “.05 21.01 22.55 21.48 20.15 21.15 Book Value (In ₹) 97.28 97.28 102.33 102.33 106.55 106.55 111.87 111.87 114.05 114.05 NIM 2.73 2.80 2.55 2.55 2.50 2.52 2.45 2.50 2.54 2.51 Page 22 5.28 5.27 5.21 5.18 5.09 Mar'25 Jun'25 Sep'25 Dec'25 Mar'26 Cost Of Funds(%) 7.65 7.43 7.34 7.29 7.22 Mar'25 Jun'25 Sep'25 Dec'25 Mar'26 Yield on Funds(%) 6.96 6.88 6.90 6.88...” | `presentation_May_2026_affb4bee-b876-4127-b8c7-d177c1b68b9e.txt` |
| numeric excerpt | “___________________________________ सिचवीय िवभाग Secretarial Department Ůधान कायाŊलय Head Office F +91 80 22248831 112, जे सी रोड, बŐगलूŜ - 560002 112 J C Road, Bengaluru - 560002 T +91 80 22100250 E-Mail - hosecretarial@canarabank.com www.canarabank.bank.in Ref: SD:79/80/11/12::2026-27 11.05.2026 The Vice President BSE Ltd. Phiroze Jeejeebhoy Towers Dala...” | `quarterly_AnnPdfOpen.txt` |

**Balance-sheet markers parsed from Screener annual table:** Borrowing: 57538, 89665, 155288; Deposits: 1312242, 1456495, 1568333; Reserves: 90319, 103603, 115891; Total Liabilities: 1535018, 1730691, 1887325.
**Cash-flow markers parsed from Screener annual table:** Cash from Operating Activity: 15046, 60669, 7942; Net Cash Flow: 9462, 54725, 335; Free Cash Flow: 13793, 61830, 6652.

**Agent's doc-grounded read:** Positive read: docs include operating KPI or margin evidence. Risk read: absence of a clear risk quote in the selected excerpts is not evidence that no risk exists.

## 12. Final call: BUY / HOLD / SELL

**Decision: HOLD.** Canara Bank scores **62.12/100**. The strongest pillars are **F&O tradeability 10.00/10, Promoter 9.00/9, Valuation 12.25/13**, while the weakest are **Balance sheet 0.00/10, Quality 4.18/18**. The decision is grounded in cached Screener fundamentals, the local batch score components, and the document snippets above.

| Portfolio cell | View |
|---|---|
| Rating | **HOLD** |
| Target horizon | 6-18 months; shorter only if the thesis is explicitly event-driven |
| Key support | F&O tradeability 10.00/10, Promoter 9.00/9, Valuation 12.25/13 |
| Key risk | Balance sheet 0.00/10, Quality 4.18/18 |

FINAL TRANSACTION PROPOSAL: **HOLD**

## 13. F&O instrument card

| Field | Value |
|---|---:|
| F&O symbol | `CANBK` |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size current / next | 6750 / 6750 |
| Last close used | ₹129 |
| Contract value at CMP | ₹8.71 Lakh |
| Est. initial margin (~20%) | ₹1.74 Lakh |
| Current futures basis | Not available in local batch cache |
| Open interest / 4w OI trend | Not available in local batch cache |
| ATM IV | Not available in local batch cache |
| Suggested lots for ₹5L margin pool | 2 lot(s), before MTM buffer |
| Rollover cost estimate | Live basis absent; scenario **0.5%/month** = ~₹0.52 Lakh per lot per year |
| Liquidity rating | Unrated from cache — verify live OI; classify excellent >50k lots, acceptable >10k, illiquid <10k |

### Futures position sizing stress test

| Leverage scenario | Lots | Notional exposure | Initial margin | P&L at -30% | P&L at -20% | P&L at -10% | P&L at +10% | P&L at +20% | P&L at +30% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1× | 1 | ₹8.71 Lakh | ₹1.74 Lakh | ₹-261,225 | ₹-174,150 | ₹-87,075 | ₹87,075 | ₹174,150 | ₹261,225 |
| 2× | 2 | ₹17.41 Lakh | ₹3.48 Lakh | ₹-522,450 | ₹-348,300 | ₹-174,150 | ₹174,150 | ₹348,300 | ₹522,450 |
| 3× | 3 | ₹26.12 Lakh | ₹5.22 Lakh | ₹-783,675 | ₹-522,450 | ₹-261,225 | ₹261,225 | ₹522,450 | ₹783,675 |

Interpretation: one lot is the base unit; the ±10/20/30% table uses contract value from the batch JSON, not a live futures quote. Because basis/OI/IV are missing locally, any actual futures order must re-check liquidity, roll spread and margin on the trading terminal.

## 14. Cash-vs-futures decision

| Route | Capital tied up | Exposure | Main advantage | Main risk |
|---|---:|---:|---|---|
| Pure cash | ₹8.71 Lakh for one-lot equivalent | 1× | Best for 6-18 month thesis; no rollover | Full cash outlay |
| Pure futures | ₹1.74 Lakh per lot + MTM buffer | 1× notional | Capital efficient for <3 month tactical view | Margin calls; rollover cost not cached |
| Cash core + futures overlay | Cash starter + ₹1.74 Lakh per overlay lot | 1.2-2× | Balances long thesis with tactical leverage | Needs strict stop and cash buffer |

**Recommendation:** cash or no incremental exposure; avoid naked futures until the weak pillars improve. Section 10 sets the cash plan and Section 13 shows that one futures lot controls ₹8.71 Lakh with only ₹1.74 Lakh margin, so leverage can overwhelm the fundamental thesis if the trade moves against you.

FINAL TRANSACTION PROPOSAL: **HOLD**
