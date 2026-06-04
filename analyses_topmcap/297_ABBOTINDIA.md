# 297. Abbott India Ltd. (ABBOTINDIA) — next-250 top-mcap deep dive

> Composite score: **16.63/100**  |  Batch rank: **#247**  |  Output slot: **#297**  |  Sector: **Healthcare**  |  F&O: Not F&O eligible

## 1. Snapshot

| Metric | Value | Metric | Value |
|---|---:|---|---:|
| Ticker | **ABBOTINDIA** | Company | **Abbott India Ltd.** |
| Market cap | — | Current price | — |
| Stock P/E | — | P/B | — |
| ROE | — | ROCE | — |
| Dividend yield | — | 52w high / low | — |
| Sector | Healthcare | Industry | Pharmaceuticals |
| Promoter | 75.0% | FII / DII | 0.3% / 8.9% |
| 52w range position | — | F&O contract value | — |

Source: batch JSON plus cached Screener HTML `data/screener_pages/ABBOTINDIA.html`. Blank values mean the local cache did not expose the number; no network lookup was attempted.

## 2. Why this stock made the top-N basket

- **Top-mcap scan inclusion:** output slot **#297** in the next-250 analysis set; batch score rank field is **#247**.
- **Composite score:** **16.63/100** from the quick-score framework.
- **Strongest pillars:** Promoter 9.00/9, Momentum / consistency 4.10/9, Institutional flow 1.53/9.
- **Weakest pillars:** Growth 0.00/22, Valuation 0.00/13. These are the first diligence/sizing constraints.
- **F&O relevance:** not F&O eligible in the batch file, so it is cash-only for this workflow.

## 3. Quality scorecard (component breakdown)

| Pillar | Score | Max | Read |
|---|---:|---:|---|
| Growth | 0.00 | 22 | Weak pillar; this constrains sizing. |
| Quality | 2.00 | 18 | Weak pillar; this constrains sizing. |
| Valuation | 0.00 | 13 | Weak pillar; this constrains sizing. |
| Balance sheet | 0.00 | 10 | Weak pillar; this constrains sizing. |
| Institutional flow | 1.53 | 9 | Weak pillar; this constrains sizing. |
| Promoter | 9.00 | 9 | Strong contributor. |
| Momentum / consistency | 4.10 | 9 | Weak pillar; this constrains sizing. |
| F&O tradeability | 0.00 | 10 | Weak pillar; this constrains sizing. |

**Strongest vs weakest read:** strongest pillars are **Promoter 9.00/9, Momentum / consistency 4.10/9, Institutional flow 1.53/9**; weakest are **Growth 0.00/22, Valuation 0.00/13**. Position sizing below deliberately follows the weakest pillars, not only the headline score.

## 4. Growth profile

- **Compounded sales growth:** _Not parsed from cached screener page._
  - Insufficient cached data to compare TTM with 5-year history.
- **Compounded profit growth:** _Not parsed from cached screener page._
  - Insufficient cached data to compare TTM with 5-year history.
- **Stock price CAGR:** _Not parsed from cached screener page._
- **Return on equity history:** _Not parsed from cached screener page._
- **Current quality markers:** ROE / ROCE / dividend yield / P/E were not exposed by the local Screener cache.

## 5. Latest quarter

_Latest quarter from batch/Screener cache: **not parsed**; the cached FY26 board-outcome text provides the financial table, so those document numbers are used below._

| Metric | Q4 FY26 | FY26 / YoY read | Source |
|---|---:|---:|---|
| Revenue from operations | ₹1,709.51 Cr | FY26 ₹6,929.05 Cr vs FY25 ₹6,409.15 Cr = **+8.1%** | `data/docs/ABBOTINDIA/quarterly_AnnPdfOpen.txt` |
| Profit before tax | ₹531.23 Cr | FY26 ₹2,079.27 Cr vs FY25 ₹1,886.95 Cr = **+10.2%** | `quarterly_AnnPdfOpen.txt` |
| Profit for the period / year | ₹394.93 Cr | FY26 ₹1,552.02 Cr vs FY25 ₹1,414.44 Cr = **+9.7%** | `quarterly_AnnPdfOpen.txt` |
| Dividend | Final ₹525 + special ₹131 per share recommended | FY26 board outcome | `quarterly_AnnPdfOpen.txt` |

**Gap note:** Screener ratios/growth tables were blank in the local HTML, so this section cites the cached company filing instead of inventing Screener values.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Screener did not list machine-generated pros in the local cache/batch JSON.

**Cons**
- Screener did not list machine-generated cons in the local cache/batch JSON.

## 7. Shareholding pattern + 4-quarter trend

**Latest shareholding from batch JSON (Mar 2026):** Promoters 75.0%, FIIs 0.3%, DIIs 8.9%, Public 15.8%.

| Holder | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 |
|---|---:|---:|---:|---:|
| Promoters | 75.0% | 75.0% | 75.0% | 75.0% |
| FIIs | 0.2% | 0.2% | 0.2% | 0.3% |
| DIIs | 9.2% | 9.1% | 9.0% | 8.9% |
| Public | 15.7% | 15.7% | 15.8% | 15.8% |

**Flow read:** last visible trend gives Promoter Δ 0.0%, FII Δ 0.1%, DII Δ -0.2% over the available recent columns. Use this as local-cache evidence only.

## 8. Sector context + closest listed peers

- **Sector / industry:** Healthcare / Pharmaceuticals.
- **Screener context:** The cached Screener page contains only a peer-table placeholder (`Loading peers table ...`), so closest peers were not locally available without a network call.
- **Basket context:** This batch already contains multiple names in Consumer Durables, Power and Financial Services; sector concentration should be checked at portfolio level before adding ABBOTINDIA.

## 9. Bull / bear / neutral synthesis

**Bull case:** ABBOTINDIA has a **16.63/100** score led by **Promoter 9.00/9, Momentum / consistency 4.10/9, Institutional flow 1.53/9**. Screener-cited numbers include latest shareholding; market cap, current price, ROE and ROCE were blank in the local Screener cache, while latest shareholding with Promoters 75.0% / FIIs 0.3% / DIIs 8.9%.

**Bear case:** The main constraints are **Growth 0.00/22, Valuation 0.00/13** plus the explicit Screener cons listed above. If the weak pillars fail to improve in the next quarterly print or management disclosure, the headline score can overstate the investable quality.

**Neutral synthesis:** Treat the score as a ranking input, not a standalone decision. The Section 10 cash plan sizes ABBOTINDIA according to the weakest pillars and the Section 11 document evidence, with missing local-cache fields treated conservatively.

## 10. Trader proposal — CASH leg

**Cash call from score framework:** **SELL**.

| Item | Proposal |
|---|---|
| Entry | No fresh cash entry for this basket. |
| Stop / thesis break | If already held, use a strict exit/reassessment trigger rather than averaging down. |
| Position sizing | 0%; exclude from basket until score/doc gaps improve. |
| Review trigger | Revisit only after score improves and missing/weak pillars are fixed by hard data. |

## 11. Deep dive: latest concall + investor presentation

**Cached documents read:**
- [OK] Concall transcript (Sep 2022)
- Text: transcript_Sep_2022_Transcript-of-Investors-Meet-September-28-2022.txt
- [OK] Board Meeting Outcome for Outcome Of Board Meeting 1d - FY26 (recent)
- Text: quarterly_AnnPdfOpen.txt

Extracted local text files read: **2** file(s). Evidence below quotes local `.txt` files; malformed OCR is left as-is where necessary.

| Required lens | Local cached evidence / direct excerpt |
|---|---|
| Order book / demand / operating scale | `transcript_Sep_2022_Transcript-of-Investors-Meet-September-28-2022.txt`: “have seen this trend of professional fees increasing over the last t wo years, it’s almost doubled. As a percentage of revenue has gone up by around 1%. So, can you throw some light, on why the increase? Rajiv Sonalker: So, that also includes a lot of automation projects and things like that which we have incorporated, especially in these last few years, there have been a lot of automation that has come into that we have implemented during the years. So, that’s really contributing a lot more to it. Participant: So,…” |
| Capex / capacity / expansion | `quarterly_AnnPdfOpen.txt`: “. in Crores ) As at As at March '31 March '31 Particulars 2026 2025 Audited Audited ASSETS Non-current Assets Property, plant and equipment 162.21 133.61 Capital work-in-progress 5.51 18.08 Intangible assets 3.78 6.46 Right of use assets 165.33 195.91 Financial assets Other financial assets 2,347.60 756.38 Deferred tax assets (net) 25.97 14.96 Non-current tax assets (net) 19.75 24.67 Other non-current assets 1.09 3.85 Total Non-current Assets 2,731.24 1,153.92 Current Assets Inventories 947.26 882.04 Financial asse…” |
| Guidance / FY26-FY27 outlook | `quarterly_AnnPdfOpen.txt`: “an arise from fraud or error and are considered material if, individually or in the aggregate, they could reasonably be expected to influence the economic decisions of users taken on the basis of this Statement. 8. As part of an audit in accordance with the Standards on Auditing, specified under section 143(10) of the Act, we exercise professional judgment and maintain professional skepticism throughout the audit. We also: • Identify and assess the risks of material misstatement of the Statement, whether due to fra…” |
| Margin / profitability | `transcript_Sep_2022_Transcript-of-Investors-Meet-September-28-2022.txt`: “years , sample size from FY18 to FY22, what we have seen a significant margin what we have seen both at like gross and EBITDA, but when we say that large part of the things are coming from the productivity increase, but in this four years now we have seen EBITDA margin improvement of 600 basis points or six percentage point. So, if I bifurcate the 600 basis points, 400 basis point is coming from the gross side and 200 basis point is coming from your OPEX side or other expense side. So, coming to the cross side, bec…” |
| Debt / balance sheet / capital | `quarterly_AnnPdfOpen.txt`: “ination of leases 0.15 (0.59) Interest income (258.20) {258.10) Finance costs 24.99 11.43 Allowance for credit impaired debts 3.16 1.98 Allowance/(write back) for credit impaired advances and deposits 0.13 (0.14) Liabilities/ provisions no longer required written back (3.33) {14.09) Changes in contractual liability in intangible assets - 2.45 Share based compensation expense 12.65 12.31 Operating Profit before working capital changes 1,929.42 1,715.60 Working capital changes : {Increase)/ Decrease in Trade receivab…” |
| Risks / headwinds | `transcript_Sep_2022_Transcript-of-Investors-Meet-September-28-2022.txt`: “over there. You asked about how it would improve going forward, I can’t really talk about that you’ve seen the kind of inflation which has happened now is touched seven, seven and a half percent, exchange rate today is gone beyond Rs.81 to $1. So, that’s very, very difficult to tell. There has been a lot of initiatives taken by procurement team and the manufacturing teams in trying to make sure that the COGS is really kept under control. Besides, of course, the fact that the product mix has changed. As f ar as the …” |

## 12. Final call: BUY / HOLD / SELL

**Call: SELL.** The decision is driven by a **16.63/100** composite score: score is below the investable threshold for this basket or key local-cache fields are too weak/missing for fresh capital.

| Decision cell | View |
|---|---|
| Rating | **SELL** |
| Target time horizon | 12-18 months for cash thesis; futures only tactical if applicable |
| Suggested cash sizing | 0%; exclude from basket until score/doc gaps improve |
| Key positive | Promoter 9.00/9, Momentum / consistency 4.10/9, Institutional flow 1.53/9 |
| Key risk | Growth 0.00/22, Valuation 0.00/13 |
| Instrument note | Cash-only: no NSE futures contract available in the batch metadata. |

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. Not F&O eligible — equity-only

Not F&O eligible — equity-only.

---

## Appendix: sources used

- Batch JSON: `data/next250_batches/batch_7.json` entry for `ABBOTINDIA` (score, F&O fields, top ratios, pros/cons, shareholding and latest quarter).
- Screener HTML cache: `data/screener_pages/ABBOTINDIA.html`; Screener URL recorded in batch: https://www.screener.in/company/ABBOTINDIA/consolidated/.
- Docs cache: `data/docs/ABBOTINDIA`.
  - `quarterly_AnnPdfOpen.txt`
  - `transcript_Sep_2022_Transcript-of-Investors-Meet-September-28-2022.txt`
- No network access was used in this batch subagent run; missing basis/OI/IV/peer rows were not invented.

FINAL TRANSACTION PROPOSAL: **SELL**
