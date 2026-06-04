# 289. Lenskart Solutions Ltd. (LENSKART) — next250 deep dive

> Composite score: **21.89/100**  |  Mcap: **₹82,758 Cr**  |  Sector: **Consumer Services**  |  F&O: **Not F&O eligible — equity-only**

## 1. Snapshot

| Key fact | Value | Key fact | Value |
|---|---:|---|---:|
| Ticker | **LENSKART** | Company | **Lenskart Solutions Ltd.** |
| Market cap | ₹ 82,758 Cr. | Current price | ₹ 477 |
| Stock P/E | 218 | P/B | 13.03× |
| ROE | 4.32 % | ROCE | 5.57 % |
| Dividend yield | 0.00 % | 52w high / low | ₹ 560 / 356 |
| Sector | Consumer Services | Industry | Speciality Retail |
| FII / DII | 4.3% / 15.5% | Promoter | 17.6% |
| 52w range position | 59.3% | F&O contract value | — |

Source: batch row in `data\next250_batches\batch_19.json` plus cached screener page `data/screener_pages/LENSKART.html`. No network calls were made.

## 2. Why this stock made the top-N

- **Universe/output rank:** file rank #289 in the next250 deep-dive output; batch score rank marker #239.
- **Market-cap anchor:** ₹82,758 Cr keeps it inside the broad top-market-cap scan universe.
- **Composite score:** 21.89/100.
- **Strongest pillar:** Momentum 4.10/9 — Adequate / mixed.
- **Weakest pillar:** Quality 0.00/18 — this is the first diligence focus.
- This is **not F&O eligible** in the batch data, so it can only enter the cash basket, not the user's preferred futures sleeve.

## 3. Quality scorecard (component breakdown)

| Component | Pts | Max | Interpretation |
|---|---:|---:|---|
| Growth | 6.00 | 22 | Weak / watch |
| Quality | 0.00 | 18 | Weak / watch |
| Valuation | 0.50 | 13 | Weak / watch |
| Balance Sheet | 4.00 | 10 | Weak / watch |
| Institutional | 3.29 | 9 | Weak / watch |
| Promoter | 4.00 | 9 | Weak / watch |
| Momentum | 4.10 | 9 | Adequate / mixed |
| Fno | 0.00 | 10 | Weak / watch |

Overall read: **21.89/100**. The strongest pillar is **momentum**; the weakest is **quality**. This explicit strongest/weakest contrast drives the final sizing.

## 4. Growth profile

| Metric | 10Y | 5Y | 3Y | TTM / Last year |
|---|---:|---:|---:|---:|
| Compounded Sales Growth | — | — | 64.0% | 23.0% |
| Compounded Profit Growth | — | — | 64.0% | 4938.0% |
| Stock Price CAGR | — | — | — | — |
| Return on Equity | — | 1.0% | 1.0% | 4.0% |

Growth read: the table is parsed from Screener `ranges-table` blocks. Negative or blank cells are treated as real weaknesses rather than filled with estimates.

## 5. Latest quarter

_Latest parsed quarter: **Dec 2025**._

| Item | Latest | Recent trend from screener table |
|---|---:|---|
| Sales | 2308 | 1,736 | 1,669 | 1,894 | 2,096 | 2,308 |
| Operating Profit | 462 | 286 | 210 | 336 | 413 | 462 |
| OPM % | 20% | 16% | 13% | 18% | 20% | 20% |
| Net Profit | 133 | 86 | 2 | 61 | 103 | 133 |
| EPS in Rs | 0.76 | 11.08 | 0.02 | 0.78 | 1.24 | 0.76 |
Recent quarter columns parsed: ** | Sep 2024 | Dec 2024 | Jun 2025 | Sep 2025 | Dec 2025**.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Screener did not list machine-generated pros in the cached/batch data.

**Cons**
- Stock is trading at 13.0 times its book value
- Promoter holding is low: 17.6%
- Company has a low return on equity of 1.16% over last 3 years.
- Company might be capitalizing the interest cost
- Earnings include an other income of Rs.351 Cr.

## 7. Shareholding pattern + 4-quarter trend

Latest shareholding quarter: **Mar 2026**.

| Holder | Latest | Last 5 disclosed quarters | Change |
|---|---:|---|---:|
| Promoters | 17.6% | 17.57% → 17.55% | 17.57% → 17.55% (-0.02 pp) |
| FIIs | 4.3% | 3.86% → 4.26% | 3.86% → 4.26% (+0.40 pp) |
| DIIs | 15.5% | 15.86% → 15.48% | 15.86% → 15.48% (-0.38 pp) |
| Government | — | — | — |
| Public | 62.3% | 62.30% → 62.30% | 62.30% → 62.30% (+0.00 pp) |
Columns used: ** | Dec 2025 | Mar 2026** from cached screener shareholding table.

## 8. Sector context + closest 3 listed peers

Sector/industry from Screener/batch: **Consumer Services / Speciality Retail**.

| Local peer | Industry | Mcap | Composite score | Relevance |
|---|---|---:|---:|---|
| DMART — Avenue Supermarts Ltd. | Consumer Services | ₹282,840 Cr | 50.22 | same sector |
| ETERNAL — Eternal Ltd. | Consumer Services | ₹229,486 Cr | 40.72 | same sector |
| TRENT — Trent Ltd. | Consumer Services | ₹145,150 Cr | 75.74 | same sector |

Peer caveat: Screener peer table itself is not embedded in the cached HTML (only the placeholder is present), so the peer list above uses the local `nifty50_ranked` + `next250_ranked` cache rather than fetching anything.

## 9. Bull / bear / neutral synthesis

**Bull case**
- The bull case is mainly that local documents and shareholding support continued monitoring, even though the score is not high enough for a large allocation.

**Bear case**
- Weakest score pillar is quality at only 0.00/18.
- P/E 218.0 is high; valuation can compress on a miss.
- P/B 13.0× leaves limited balance-sheet margin of safety.
- Screener cons: Stock is trading at 13.0 times its book value; Promoter holding is low: 17.6%.
- Not F&O eligible, so the user cannot implement it via futures.

**Neutral synthesis:** Neutral stance: size according to score and evidence depth. A SELL call here means avoid new capital in this basket until the weakest pillar improves.

## 10. Trader proposal — CASH leg

| Decision cell | Proposal |
|---|---|
| Cash call | **SELL** |
| Suggested allocation | 0% new allocation (reject / exit for this basket) |
| Entry plan | Do not initiate at ~₹477; wait for valuation reset or earnings evidence. |
| Stop / invalidation | If already held, use ₹420 as a review/exit trigger and avoid adding. |
| Positioning note | Use cash for the core; futures, where available, are handled separately in Sections 13-14. |

## 11. Deep dive: latest concall + investor presentation

**Documents/text caches read:**
- `data/docs/LENSKART/presentation_Feb_2026_Reg30-ShareholderLetter.txt`
- `data/docs/LENSKART/transcript_Feb_2026_ef33749c-6258-43ec-8b3e-c83c8e5421d7.txt`

**Doc-grounded evidence:**
- Q3 FY26 shareholder letter: revenue grew 37.4% YoY, EBITDA grew 90.6%, EBITDA margin expanded from 14.5% to 20.0%, and PAT tripled YoY.
- Q3 FY26 shareholder letter: India delivered 27.8% same-store sales growth and 35.8% same-pincode sales growth; 6.3 million eye tests were conducted (+54% YoY).
- Q3 FY26 shareholder letter: 195 net new stores were added in Q3 and 420 stores in 9MFY26; location intelligence indicates runway for 4,500 more India stores.
- Q3 FY26 shareholder letter: international grew 32.7% YoY and had 705 stores; 9M FY26 international EBITDA margin was 18.4%, up from 15.7%.
- The operating story is exceptional, but screener P/E 218, P/B ~13, promoter holding 17.55% and no F&O contract make it unsuitable for this futures-oriented basket at current price.

Doc-adjusted read: the cached documents were used to validate whether the screener score is backed by management disclosures. Where the text cache only contains an exchange wrapper, the analysis explicitly treats that as weaker evidence.

## 12. Final call: BUY / HOLD / SELL

**Rating: SELL.** For this basket, SELL means avoid/reject fresh capital (or reduce if already held); the risk/reward is not attractive versus stronger alternatives.

5+ cited facts used in the decision:
1. Screener/batch: composite score 21.89/100; strongest pillar momentum 4.10/9, weakest pillar quality 0.00/18.
2. Screener top ratios: current price ₹ 477, market cap ₹ 82,758 Cr., P/E 218, ROCE 5.57 %, ROE 4.32 %.
3. Screener growth: sales 5y —, profit 5y —, TTM profit 4938.0%.
4. Screener latest quarter: Dec 2025; sales 2308, net profit 133, OPM 20%.
5. Screener shareholding: promoter 17.6%, FII 4.3%, DII 15.5% as of Mar 2026.
6. Docs: Q3 FY26 shareholder letter: revenue grew 37.4% YoY, EBITDA grew 90.6%, EBITDA margin expanded from 14.5% to 20.0%, and PAT tripled YoY.
7. Docs: Q3 FY26 shareholder letter: India delivered 27.8% same-store sales growth and 35.8% same-pincode sales growth; 6.3 million eye tests were conducted (+54% YoY).
8. Batch F&O: not F&O eligible, so implementation is equity-only.

This is research, not financial advice.

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. Not F&O eligible — equity-only

Not F&O eligible — equity-only. Section 14 is intentionally skipped per batch rules; use only cash-market sizing from Section 10.

---

## Appendix: local sources used

- Batch JSON: `data\next250_batches\batch_19.json` entry for `LENSKART`; used for score components, F&O fields, top ratios, pros/cons, shareholding and latest-quarter snapshot.
- Screener HTML cache: `data/screener_pages/LENSKART.html`; used for top ratios, growth ranges, quarterly history and shareholding trend.
- Cached document text: `data/docs/LENSKART/presentation_Feb_2026_Reg30-ShareholderLetter.txt`.
- Cached document text: `data/docs/LENSKART/transcript_Feb_2026_ef33749c-6258-43ec-8b3e-c83c8e5421d7.txt`.
- Shareholding trend: Promoters across  | Dec 2025 | Mar 2026 = 17.57% → 17.55%.
- Shareholding trend: FIIs across  | Dec 2025 | Mar 2026 = 3.86% → 4.26%.
- Shareholding trend: DIIs across  | Dec 2025 | Mar 2026 = 15.86% → 15.48%.
- Shareholding trend: Public across  | Dec 2025 | Mar 2026 = 62.30% → 62.30%.

FINAL TRANSACTION PROPOSAL: **SELL**
