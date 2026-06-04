# 209. Voltas Ltd. (VOLTAS) — next250 deep dive

> Composite score: **46.95/100**  |  Mcap: **₹41,645 Cr**  |  Sector: **Consumer Durables**  |  F&O: **lot 375, margin ~₹94,425**

## 1. Snapshot

| Key fact | Value | Key fact | Value |
|---|---:|---|---:|
| Ticker | **VOLTAS** | Company | **Voltas Ltd.** |
| Market cap | ₹ 41,645 Cr. | Current price | ₹ 1,259 |
| Stock P/E | 80.3 | P/B | 6.56× |
| ROE | 13.5 % | ROCE | 17.6 % |
| Dividend yield | 0.56 % | 52w high / low | ₹ 1,582 / 1,187 |
| Sector | Consumer Durables | Industry | Household Appliances |
| FII / DII | 18.4% / 38.3% | Promoter | 30.3% |
| 52w range position | 18.2% | F&O contract value | ₹4.72 Lakh |

Source: batch row in `data\next250_batches\batch_19.json` plus cached screener page `data/screener_pages/VOLTAS.html`. No network calls were made.

## 2. Why this stock made the top-N

- **Universe/output rank:** file rank #209 in the next250 deep-dive output; batch score rank marker #159.
- **Market-cap anchor:** ₹41,645 Cr keeps it inside the broad top-market-cap scan universe.
- **Composite score:** 46.95/100.
- **Strongest pillar:** Fno 10.00/10 — Strong pillar.
- **Weakest pillar:** Valuation 1.06/13 — this is the first diligence focus.
- F&O availability adds execution flexibility: lot 375 for MAY-26 with estimated margin ₹94,425.

## 3. Quality scorecard (component breakdown)

| Component | Pts | Max | Interpretation |
|---|---:|---:|---|
| Growth | 6.40 | 22 | Weak / watch |
| Quality | 2.55 | 18 | Weak / watch |
| Valuation | 1.06 | 13 | Weak / watch |
| Balance Sheet | 6.00 | 10 | Adequate / mixed |
| Institutional | 8.56 | 9 | Strong pillar |
| Promoter | 7.00 | 9 | Strong pillar |
| Momentum | 5.38 | 9 | Adequate / mixed |
| Fno | 10.00 | 10 | Strong pillar |

Overall read: **46.95/100**. The strongest pillar is **fno**; the weakest is **valuation**. This explicit strongest/weakest contrast drives the final sizing.

## 4. Growth profile

| Metric | 10Y | 5Y | 3Y | TTM / Last year |
|---|---:|---:|---:|---:|
| Compounded Sales Growth | 12.0% | 15.0% | 25.0% | -5.0% |
| Compounded Profit Growth | 9.0% | 9.0% | 18.0% | -28.0% |
| Stock Price CAGR | 15.0% | 5.0% | 16.0% | 0.0% |
| Return on Equity | 11.0% | 9.0% | 8.0% | 13.0% |

Growth read: the table is parsed from Screener `ranges-table` blocks. Negative or blank cells are treated as real weaknesses rather than filled with estimates.

## 5. Latest quarter

_Latest parsed quarter: **Dec 2025**._

| Item | Latest | Recent trend from screener table |
|---|---:|---|
| Sales | 3071 | 2,619 | 3,105 | 4,768 | 3,939 | 2,347 | 3,071 |
| Operating Profit | 145 | 130 | 165 | 301 | 153 | 34 | 145 |
| OPM % | 5% | 5% | 5% | 6% | 4% | 1% | 5% |
| Net Profit | 84 | 133 | 131 | 236 | 141 | 32 | 84 |
| EPS in Rs | 2.57 | 4.05 | 3.99 | 7.28 | 4.24 | 1.04 | 2.57 |
Recent quarter columns parsed: **Sep 2024 | Dec 2024 | Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025**.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company has been maintaining a healthy dividend payout of 68.0%

**Cons**
- Stock is trading at 6.54 times its book value
- Company has a low return on equity of 7.67% over last 3 years.
- Earnings include an other income of Rs.249 Cr.

## 7. Shareholding pattern + 4-quarter trend

Latest shareholding quarter: **Mar 2026**.

| Holder | Latest | Last 5 disclosed quarters | Change |
|---|---:|---|---:|
| Promoters | 30.3% | 30.30% → 30.30% → 30.30% → 30.30% → 30.30% | 30.30% → 30.30% (+0.00 pp) |
| FIIs | 18.4% | 21.95% → 21.16% → 20.26% → 18.41% → 18.44% | 21.95% → 18.44% (-3.51 pp) |
| DIIs | 38.3% | 32.99% → 33.15% → 35.62% → 37.74% → 38.28% | 32.99% → 38.28% (+5.29 pp) |
| Government | 0.1% | 0.21% → 0.21% → 0.21% → 0.14% → 0.11% | 0.21% → 0.11% (-0.10 pp) |
| Public | 12.9% | 14.53% → 15.17% → 13.61% → 13.40% → 12.86% | 14.53% → 12.86% (-1.67 pp) |
Columns used: **Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026** from cached screener shareholding table.

## 8. Sector context + closest 3 listed peers

Sector/industry from Screener/batch: **Consumer Durables / Household Appliances**.

| Local peer | Industry | Mcap | Composite score | Relevance |
|---|---|---:|---:|---|
| TITAN — Titan Company Ltd. | Consumer Durables | ₹362,749 Cr | 78.09 | same sector |
| ASIANPAINT — Asian Paints Ltd. | Consumer Durables | ₹251,075 Cr | 56.35 | same sector |
| HAVELLS — Havells India Ltd. | Consumer Durables | ₹75,211 Cr | 56.68 | same sector |

Peer caveat: Screener peer table itself is not embedded in the cached HTML (only the placeholder is present), so the peer list above uses the local `nifty50_ranked` + `next250_ranked` cache rather than fetching anything.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Strongest score pillar is fno at 10.00/10.
- Screener pros are supportive: Company has been maintaining a healthy dividend payout of 68.0%.
- F&O eligibility improves execution flexibility for tactical exposure.

**Bear case**
- Weakest score pillar is valuation at only 1.06/13.
- P/E 80.3 is high; valuation can compress on a miss.
- P/B 6.6× leaves limited balance-sheet margin of safety.
- TTM profit growth is -28%, signalling near-term earnings pressure.
- Screener cons: Stock is trading at 6.54 times its book value; Company has a low return on equity of 7.67% over last 3 years..

**Neutral synthesis:** Neutral stance: size according to score and evidence depth. A SELL call here means avoid new capital in this basket until the weakest pillar improves.

## 10. Trader proposal — CASH leg

| Decision cell | Proposal |
|---|---|
| Cash call | **SELL** |
| Suggested allocation | 0% new allocation (reject / exit for this basket) |
| Entry plan | Do not initiate at ~₹1,259; wait for valuation reset or earnings evidence. |
| Stop / invalidation | If already held, use ₹1,108 as a review/exit trigger and avoid adding. |
| Positioning note | Use cash for the core; futures, where available, are handled separately in Sections 13-14. |

## 11. Deep dive: latest concall + investor presentation

**Documents/text caches read:**
- `data/docs/VOLTAS/presentation_Feb_2026_a3573d97-38c0-4e85-ba1e-609d2ee44337.txt`
- `data/docs/VOLTAS/quarterly_AnnPdfOpen.txt`
- `data/docs/VOLTAS/transcript_Feb_2026_3767d8f8-89fd-4098-91fc-e1a8a56ec383.txt`

**Doc-grounded evidence:**
- Q3 FY26 presentation: consolidated total income was ₹3,120 Cr versus ₹3,164 Cr YoY; PBT was ₹116 Cr after ₹26 Cr Labour Code impact versus ₹191 Cr last year.
- Q3 FY26 presentation: net profit was ₹84 Cr versus ₹131 Cr last year; nine-month total income was ₹9,552 Cr versus ₹10,890 Cr, and 9M net profit ₹257 Cr versus ₹599 Cr.
- Q3 FY26 presentation: RAC business remained the anchor with 17.9% YTD market share; Voltbek had ~6.2% refrigerator share and ~8.2% washing-machine share YTD.
- Q3 FY26 presentation: projects business added stability via execution/order pipeline, but consumer categories faced mixed demand and competitive support costs.
- Docs confirm brand strength, but earnings compression plus screener P/E 80.3 and TTM profit growth -28% make the risk/reward unattractive.

Doc-adjusted read: the cached documents were used to validate whether the screener score is backed by management disclosures. Where the text cache only contains an exchange wrapper, the analysis explicitly treats that as weaker evidence.

## 12. Final call: BUY / HOLD / SELL

**Rating: SELL.** For this basket, SELL means avoid/reject fresh capital (or reduce if already held); the risk/reward is not attractive versus stronger alternatives.

5+ cited facts used in the decision:
1. Screener/batch: composite score 46.95/100; strongest pillar fno 10.00/10, weakest pillar valuation 1.06/13.
2. Screener top ratios: current price ₹ 1,259, market cap ₹ 41,645 Cr., P/E 80.3, ROCE 17.6 %, ROE 13.5 %.
3. Screener growth: sales 5y 15.0%, profit 5y 9.0%, TTM profit -28.0%.
4. Screener latest quarter: Dec 2025; sales 3071, net profit 84, OPM 5%.
5. Screener shareholding: promoter 30.3%, FII 18.4%, DII 38.3% as of Mar 2026.
6. Docs: Q3 FY26 presentation: consolidated total income was ₹3,120 Cr versus ₹3,164 Cr YoY; PBT was ₹116 Cr after ₹26 Cr Labour Code impact versus ₹191 Cr last year.
7. Docs: Q3 FY26 presentation: net profit was ₹84 Cr versus ₹131 Cr last year; nine-month total income was ₹9,552 Cr versus ₹10,890 Cr, and 9M net profit ₹257 Cr versus ₹599 Cr.
8. Batch F&O: eligible with lot size 375 / 375, estimated margin ₹94,425.

This is research, not financial advice.

FINAL TRANSACTION PROPOSAL: **SELL**

## 13. F&O instrument card

| Field | Value |
|---|---|
| F&O symbol | VOLTAS |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size (current / next) | 375 / 375 |
| Last close used | ₹1,259 |
| Contract value (1 lot) | ₹4.72 Lakh |
| Est. initial margin (~20%) | ₹94,425 |
| Current futures basis | Not populated in the local batch/quote cache; must be checked live before order entry. |
| Open interest / 4w OI trend | Not populated in the local batch/quote cache; liquidity rating is therefore conservative/unknown. |
| ATM IV | Not populated in the local batch/quote cache; option-premium read unavailable offline. |
| Suggested futures position | 0 lots — futures not recommended for a negative / reject call. |

### Futures stress test for 1 / 2 / 3 lots

| Lots | Margin used | P&L @ -30% | P&L @ -20% | P&L @ -10% | P&L @ +10% | P&L @ +20% | P&L @ +30% |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | ₹94,425 | ₹-1.42 Lakh | ₹-94,425 | ₹-47,212 | ₹47,212 | ₹94,425 | ₹1.42 Lakh |
| 2 | ₹1.89 Lakh | ₹-2.83 Lakh | ₹-1.89 Lakh | ₹-94,425 | ₹94,425 | ₹1.89 Lakh | ₹2.83 Lakh |
| 3 | ₹2.83 Lakh | ₹-4.25 Lakh | ₹-2.83 Lakh | ₹-1.42 Lakh | ₹1.42 Lakh | ₹2.83 Lakh | ₹4.25 Lakh |

Rollover cost estimate: live basis is not cached. A labelled scenario of 0.5% monthly basis would cost about **₹28,328 per lot per year**; replace with actual NSE spread before trading.
Liquidity/notional read: notional is **low** at ₹4.72 Lakh; because OI is missing locally, treat liquidity as **unknown until live OI confirms >10k lots**.

## 14. Cash-vs-futures decision

| Route | Capital used | Exposure | Best use |
|---|---:|---:|---|
| Pure cash | ₹4.72 Lakh for one-lot equivalent notional | 1× | 6-18 month thesis, no rollover cost, dividend capture |
| Pure futures | ₹94,425 margin per lot | 1 lot = ₹4.72 Lakh notional | Short tactical window; high MTM discipline required |
| Cash + futures overlay | Cash core + ₹94,425 margin | 1.5-2× | Event/result trade while retaining long-term core |
| Avoid futures | ₹0 | 0× | Use when call is SELL/HOLD with unresolved earnings or valuation risk |

Recommendation: Use **neither fresh cash nor futures** for this basket now. Futures would amplify a weak score/valuation setup and are not justified until the call improves. This explicitly follows Section 10 cash sizing and Section 13 notional/margin risk.

---

## Appendix: local sources used

- Batch JSON: `data\next250_batches\batch_19.json` entry for `VOLTAS`; used for score components, F&O fields, top ratios, pros/cons, shareholding and latest-quarter snapshot.
- Screener HTML cache: `data/screener_pages/VOLTAS.html`; used for top ratios, growth ranges, quarterly history and shareholding trend.
- Cached document text: `data/docs/VOLTAS/presentation_Feb_2026_a3573d97-38c0-4e85-ba1e-609d2ee44337.txt`.
- Cached document text: `data/docs/VOLTAS/quarterly_AnnPdfOpen.txt`.
- Cached document text: `data/docs/VOLTAS/transcript_Feb_2026_3767d8f8-89fd-4098-91fc-e1a8a56ec383.txt`.
- Shareholding trend: Promoters across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 30.30% → 30.30% → 30.30% → 30.30% → 30.30%.
- Shareholding trend: FIIs across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 21.95% → 21.16% → 20.26% → 18.41% → 18.44%.
- Shareholding trend: DIIs across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 32.99% → 33.15% → 35.62% → 37.74% → 38.28%.
- Shareholding trend: Government across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 0.21% → 0.21% → 0.21% → 0.14% → 0.11%.
- Shareholding trend: Public across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 14.53% → 15.17% → 13.61% → 13.40% → 12.86%.

FINAL TRANSACTION PROPOSAL: **SELL**
