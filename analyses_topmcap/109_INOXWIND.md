# 109. Inox Wind Ltd. (INOXWIND) — next250 deep dive

> Composite score: **63.57/100**  |  Mcap: **₹16,825 Cr**  |  Sector: **Capital Goods**  |  F&O: **lot 3575, margin ~₹69,498**

## 1. Snapshot

| Key fact | Value | Key fact | Value |
|---|---:|---|---:|
| Ticker | **INOXWIND** | Company | **Inox Wind Ltd.** |
| Market cap | ₹ 16,825 Cr. | Current price | ₹ 97.2 |
| Stock P/E | 33.5 | P/B | 2.52× |
| ROE | 11.7 % | ROCE | 11.5 % |
| Dividend yield | 0.00 % | 52w high / low | ₹ 198 / 74.9 |
| Sector | Capital Goods | Industry | Heavy Electrical Equipment |
| FII / DII | 14.6% / 11.0% | Promoter | 44.2% |
| 52w range position | 18.1% | F&O contract value | ₹3.47 Lakh |

Source: batch row in `data\next250_batches\batch_19.json` plus cached screener page `data/screener_pages/INOXWIND.html`. No network calls were made.

## 2. Why this stock made the top-N

- **Universe/output rank:** file rank #109 in the next250 deep-dive output; batch score rank marker #59.
- **Market-cap anchor:** ₹16,825 Cr keeps it inside the broad top-market-cap scan universe.
- **Composite score:** 63.57/100.
- **Strongest pillar:** Promoter 9.00/9 — Strong pillar.
- **Weakest pillar:** Quality 0.45/18 — this is the first diligence focus.
- F&O availability adds execution flexibility: lot 3575 for MAY-26 with estimated margin ₹69,498.

## 3. Quality scorecard (component breakdown)

| Component | Pts | Max | Interpretation |
|---|---:|---:|---|
| Growth | 21.73 | 22 | Strong pillar |
| Quality | 0.45 | 18 | Weak / watch |
| Valuation | 8.53 | 13 | Adequate / mixed |
| Balance Sheet | 5.60 | 10 | Adequate / mixed |
| Institutional | 4.26 | 9 | Adequate / mixed |
| Promoter | 9.00 | 9 | Strong pillar |
| Momentum | 4.00 | 9 | Weak / watch |
| Fno | 10.00 | 10 | Strong pillar |

Overall read: **63.57/100**. The strongest pillar is **promoter**; the weakest is **quality**. This explicit strongest/weakest contrast drives the final sizing.

## 4. Growth profile

| Metric | 10Y | 5Y | 3Y | TTM / Last year |
|---|---:|---:|---:|---:|
| Compounded Sales Growth | 3.0% | 36.0% | 79.0% | 57.0% |
| Compounded Profit Growth | 5.0% | 29.0% | 44.0% | 127.0% |
| Stock Price CAGR | 5.0% | 39.0% | 51.0% | -42.0% |
| Return on Equity | -4.0% | -10.0% | -3.0% | 12.0% |

Growth read: the table is parsed from Screener `ranges-table` blocks. Negative or blank cells are treated as real weaknesses rather than filled with estimates.

## 5. Latest quarter

_Latest parsed quarter: **Dec 2025**._

| Item | Latest | Recent trend from screener table |
|---|---:|---|
| Sales | 1207 | 733 | 911 | 1,275 | 826 | 1,119 | 1,207 |
| Operating Profit | 282 | 166 | 204 | 254 | 184 | 228 | 282 |
| OPM % | 23% | 23% | 22% | 20% | 22% | 20% | 23% |
| Net Profit | 127 | 84 | 110 | 190 | 97 | 121 | 127 |
| EPS in Rs | 0.68 | 0.19 | 0.84 | 1.35 | 0.61 | 0.53 | 0.68 |
Recent quarter columns parsed: **Sep 2024 | Dec 2024 | Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025**.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company has reduced debt.
- Company is expected to give good quarter
- Company has delivered good profit growth of 29.5% CAGR over last 5 years

**Cons**
- Stock is trading at 2.52 times its book value
- Company has a low return on equity of -2.78% over last 3 years.
- Company has high debtors of 276 days.
- Promoter holding has decreased over last 3 years: -27.8%
- Working capital days have increased from 74.9 days to 161 days

## 7. Shareholding pattern + 4-quarter trend

Latest shareholding quarter: **Mar 2026**.

| Holder | Latest | Last 5 disclosed quarters | Change |
|---|---:|---|---:|
| Promoters | 44.2% | 48.27% → 44.18% → 44.18% → 44.18% → 44.18% | 48.27% → 44.18% (-4.09 pp) |
| FIIs | 14.6% | 15.68% → 13.78% → 13.37% → 14.16% → 14.60% | 15.68% → 14.60% (-1.08 pp) |
| DIIs | 11.0% | 9.44% → 9.12% → 9.87% → 10.37% → 10.96% | 9.44% → 10.96% (+1.52 pp) |
| Government | — | — | — |
| Public | 30.2% | 26.61% → 32.93% → 32.59% → 31.30% → 30.25% | 26.61% → 30.25% (+3.64 pp) |
Columns used: **Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026** from cached screener shareholding table.

## 8. Sector context + closest 3 listed peers

Sector/industry from Screener/batch: **Capital Goods / Heavy Electrical Equipment**.

| Local peer | Industry | Mcap | Composite score | Relevance |
|---|---|---:|---:|---|
| BEL — Bharat Electronics Ltd. | Capital Goods | ₹312,966 Cr | 76.39 | same sector |
| HAL — Hindustan Aeronautics Ltd. | Capital Goods | ₹309,056 Cr | 68.96 | same sector |
| TMCV — Tata Motors Ltd. | Capital Goods | ₹159,813 Cr | 23.38 | same sector |

Peer caveat: Screener peer table itself is not embedded in the cached HTML (only the placeholder is present), so the peer list above uses the local `nifty50_ranked` + `next250_ranked` cache rather than fetching anything.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Strongest score pillar is promoter at 9.00/9.
- Screener pros are supportive: Company has reduced debt.; Company is expected to give good quarter.
- F&O eligibility improves execution flexibility for tactical exposure.

**Bear case**
- Weakest score pillar is quality at only 0.45/18.
- Screener cons: Stock is trading at 2.52 times its book value; Company has a low return on equity of -2.78% over last 3 years..

**Neutral synthesis:** Neutral stance: size according to score and evidence depth. A HOLD call here means watch/hold rather than chase until the weakest pillar improves.

## 10. Trader proposal — CASH leg

| Decision cell | Proposal |
|---|---|
| Cash call | **HOLD** |
| Suggested allocation | 2-4% starter / watchlist allocation |
| Entry plan | Buy/stagger near current price ₹97; keep 30-40% cash for a break below the 52w low. |
| Stop / invalidation | Hard stop around ₹82 (≈16% below CMP) or if the thesis metrics deteriorate. |
| Positioning note | Use cash for the core; futures, where available, are handled separately in Sections 13-14. |

## 11. Deep dive: latest concall + investor presentation

**Documents/text caches read:**
- `data/docs/INOXWIND/presentation_Feb_2026_94f984df-02fb-4e0e-801c-5d4a7529a730.txt`
- `data/docs/INOXWIND/quarterly_AnnPdfOpen.txt`
- `data/docs/INOXWIND/transcript_Feb_2026_86e8969e-f7a8-4e84-93bc-7fe21c4eba9c.txt`

**Doc-grounded evidence:**
- Q3 FY26 presentation: execution was 252 MW in Q3 FY26 and 600 MW in 9MFY26; order book was ~3.2 GW.
- Q3 FY26 presentation: FY26 orders won cumulated to ~600 MW from customers including Aditya Birla, Amplus/Gentari, Jakson and First Energy.
- Q3 FY26 presentation: consolidated EBITDA was ₹313 Cr (+39% YoY) and cash PAT ₹262 Cr (+38% YoY); 9MFY26 EBITDA ₹804 Cr (+42%) and cash PAT ₹668 Cr (+66%).
- Q3 FY26 call: management expects the order book to provide 18-24 months execution visibility and is progressing on a 4X / 4.45 MW turbine platform.
- Q3 FY26 call: management discussed FY27 revenue growth around 75% over FY26 with EBITDA margin of 20-22%, but working capital/debtor intensity remains the key risk.

Doc-adjusted read: the cached documents were used to validate whether the screener score is backed by management disclosures. Where the text cache only contains an exchange wrapper, the analysis explicitly treats that as weaker evidence.

## 12. Final call: BUY / HOLD / SELL

**Rating: HOLD.** The business has enough quality/catalyst evidence to keep on the list, but valuation, weak score pillars, missing data or cyclicality argue against a fresh aggressive buy.

5+ cited facts used in the decision:
1. Screener/batch: composite score 63.57/100; strongest pillar promoter 9.00/9, weakest pillar quality 0.45/18.
2. Screener top ratios: current price ₹ 97.2, market cap ₹ 16,825 Cr., P/E 33.5, ROCE 11.5 %, ROE 11.7 %.
3. Screener growth: sales 5y 36.0%, profit 5y 29.0%, TTM profit 127.0%.
4. Screener latest quarter: Dec 2025; sales 1207, net profit 127, OPM 23%.
5. Screener shareholding: promoter 44.2%, FII 14.6%, DII 11.0% as of Mar 2026.
6. Docs: Q3 FY26 presentation: execution was 252 MW in Q3 FY26 and 600 MW in 9MFY26; order book was ~3.2 GW.
7. Docs: Q3 FY26 presentation: FY26 orders won cumulated to ~600 MW from customers including Aditya Birla, Amplus/Gentari, Jakson and First Energy.
8. Batch F&O: eligible with lot size 3575 / 3575, estimated margin ₹69,498.

This is research, not financial advice.

FINAL TRANSACTION PROPOSAL: **HOLD**

## 13. F&O instrument card

| Field | Value |
|---|---|
| F&O symbol | INOXWIND |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size (current / next) | 3575 / 3575 |
| Last close used | ₹97 |
| Contract value (1 lot) | ₹3.47 Lakh |
| Est. initial margin (~20%) | ₹69,498 |
| Current futures basis | Not populated in the local batch/quote cache; must be checked live before order entry. |
| Open interest / 4w OI trend | Not populated in the local batch/quote cache; liquidity rating is therefore conservative/unknown. |
| ATM IV | Not populated in the local batch/quote cache; option-premium read unavailable offline. |
| Suggested futures position | 2 lot(s) maximum initially within a ₹5L per-name margin sleeve; keep the rest as MTM buffer. |

### Futures stress test for 1 / 2 / 3 lots

| Lots | Margin used | P&L @ -30% | P&L @ -20% | P&L @ -10% | P&L @ +10% | P&L @ +20% | P&L @ +30% |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | ₹69,498 | ₹-1.04 Lakh | ₹-69,498 | ₹-34,749 | ₹34,749 | ₹69,498 | ₹1.04 Lakh |
| 2 | ₹1.39 Lakh | ₹-2.08 Lakh | ₹-1.39 Lakh | ₹-69,498 | ₹69,498 | ₹1.39 Lakh | ₹2.08 Lakh |
| 3 | ₹2.08 Lakh | ₹-3.13 Lakh | ₹-2.08 Lakh | ₹-1.04 Lakh | ₹1.04 Lakh | ₹2.08 Lakh | ₹3.13 Lakh |

Rollover cost estimate: live basis is not cached. A labelled scenario of 0.5% monthly basis would cost about **₹20,849 per lot per year**; replace with actual NSE spread before trading.
Liquidity/notional read: notional is **low** at ₹3.47 Lakh; because OI is missing locally, treat liquidity as **unknown until live OI confirms >10k lots**.

## 14. Cash-vs-futures decision

| Route | Capital used | Exposure | Best use |
|---|---:|---:|---|
| Pure cash | ₹3.47 Lakh for one-lot equivalent notional | 1× | 6-18 month thesis, no rollover cost, dividend capture |
| Pure futures | ₹69,498 margin per lot | 1 lot = ₹3.47 Lakh notional | Short tactical window; high MTM discipline required |
| Cash + futures overlay | Cash core + ₹69,498 margin | 1.5-2× | Event/result trade while retaining long-term core |
| Avoid futures | ₹0 | 0× | Use when call is SELL/HOLD with unresolved earnings or valuation risk |

Recommendation: Prefer **cash/watchlist only**. If a catalyst trade is needed, restrict futures to one small lot after live liquidity and basis are checked; do not use futures as a long-term substitute. This explicitly follows Section 10 cash sizing and Section 13 notional/margin risk.

---

## Appendix: local sources used

- Batch JSON: `data\next250_batches\batch_19.json` entry for `INOXWIND`; used for score components, F&O fields, top ratios, pros/cons, shareholding and latest-quarter snapshot.
- Screener HTML cache: `data/screener_pages/INOXWIND.html`; used for top ratios, growth ranges, quarterly history and shareholding trend.
- Cached document text: `data/docs/INOXWIND/presentation_Feb_2026_94f984df-02fb-4e0e-801c-5d4a7529a730.txt`.
- Cached document text: `data/docs/INOXWIND/quarterly_AnnPdfOpen.txt`.
- Cached document text: `data/docs/INOXWIND/transcript_Feb_2026_86e8969e-f7a8-4e84-93bc-7fe21c4eba9c.txt`.
- Shareholding trend: Promoters across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 48.27% → 44.18% → 44.18% → 44.18% → 44.18%.
- Shareholding trend: FIIs across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 15.68% → 13.78% → 13.37% → 14.16% → 14.60%.
- Shareholding trend: DIIs across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 9.44% → 9.12% → 9.87% → 10.37% → 10.96%.
- Shareholding trend: Public across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 26.61% → 32.93% → 32.59% → 31.30% → 30.25%.

FINAL TRANSACTION PROPOSAL: **HOLD**
