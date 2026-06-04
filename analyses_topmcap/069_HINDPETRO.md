# 069. Hindustan Petroleum Corporation Ltd. (HINDPETRO) — next250 deep dive

> Composite score: **73.76/100**  |  Mcap: **₹83,074 Cr**  |  Sector: **Oil, Gas & Consumable Fuels**  |  F&O: **lot 2025, margin ~₹1.58 Lakh**

## 1. Snapshot

| Key fact | Value | Key fact | Value |
|---|---:|---|---:|
| Ticker | **HINDPETRO** | Company | **Hindustan Petroleum Corporation Ltd.** |
| Market cap | ₹ 83,074 Cr. | Current price | ₹ 390 |
| Stock P/E | 4.60 | P/B | 1.27× |
| ROE | 30.9 % | ROCE | 22.2 % |
| Dividend yield | 2.69 % | 52w high / low | ₹ 508 / 316 |
| Sector | Oil, Gas & Consumable Fuels | Industry | Refineries & Marketing |
| FII / DII | 17.3% / 19.6% | Promoter | 54.9% |
| 52w range position | 38.5% | F&O contract value | ₹7.90 Lakh |

Source: batch row in `data\next250_batches\batch_19.json` plus cached screener page `data/screener_pages/HINDPETRO.html`. No network calls were made.

## 2. Why this stock made the top-N

- **Universe/output rank:** file rank #69 in the next250 deep-dive output; batch score rank marker #19.
- **Market-cap anchor:** ₹83,074 Cr keeps it inside the broad top-market-cap scan universe.
- **Composite score:** 73.76/100.
- **Strongest pillar:** Promoter 9.00/9 — Strong pillar.
- **Weakest pillar:** Growth 12.67/22 — this is the first diligence focus.
- F&O availability adds execution flexibility: lot 2025 for MAY-26 with estimated margin ₹1.58 Lakh.

## 3. Quality scorecard (component breakdown)

| Component | Pts | Max | Interpretation |
|---|---:|---:|---|
| Growth | 12.67 | 22 | Adequate / mixed |
| Quality | 11.39 | 18 | Adequate / mixed |
| Valuation | 11.69 | 13 | Strong pillar |
| Balance Sheet | 6.60 | 10 | Adequate / mixed |
| Institutional | 5.91 | 9 | Adequate / mixed |
| Promoter | 9.00 | 9 | Strong pillar |
| Momentum | 6.50 | 9 | Adequate / mixed |
| Fno | 10.00 | 10 | Strong pillar |

Overall read: **73.76/100**. The strongest pillar is **promoter**; the weakest is **growth**. This explicit strongest/weakest contrast drives the final sizing.

## 4. Growth profile

| Metric | 10Y | 5Y | 3Y | TTM / Last year |
|---|---:|---:|---:|---:|
| Compounded Sales Growth | 10.0% | 14.0% | 0.0% | 2.0% |
| Compounded Profit Growth | 14.0% | 11.0% | 66.0% | 167.0% |
| Stock Price CAGR | 12.0% | 18.0% | 31.0% | 0.0% |
| Return on Equity | 22.0% | 18.0% | 28.0% | 31.0% |

Growth read: the table is parsed from Screener `ranges-table` blocks. Negative or blank cells are treated as real weaknesses rather than filled with estimates.

## 5. Latest quarter

_Latest parsed quarter: **Mar 2026**._

| Item | Latest | Recent trend from screener table |
|---|---:|---|
| Sales | 114937 | 110,608 | 109,633 | 110,825 | 100,856 | 115,153 | 114,937 |
| Operating Profit | 9211 | 5,495 | 5,788 | 7,461 | 6,852 | 6,998 | 9,211 |
| OPM % | 8% | 5% | 5% | 7% | 7% | 6% | 8% |
| Net Profit | 6065 | 2,544 | 3,415 | 4,111 | 3,859 | 4,011 | 6,065 |
| EPS in Rs | 28.50 | 11.95 | 16.05 | 19.32 | 18.14 | 18.85 | 28.50 |
Recent quarter columns parsed: **Dec 2024 | Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026**.

## 6. Pros & cons (Screener.in machine-generated)

**Pros**
- Company has reduced debt.
- Company has a good return on equity (ROE) track record: 3 Years ROE 27.8%
- Company has been maintaining a healthy dividend payout of 29.9%

**Cons**
- Screener did not list machine-generated cons in the cached/batch data.

## 7. Shareholding pattern + 4-quarter trend

Latest shareholding quarter: **Mar 2026**.

| Holder | Latest | Last 5 disclosed quarters | Change |
|---|---:|---|---:|
| Promoters | 54.9% | 54.90% → 54.90% → 54.90% → 54.90% → 54.90% | 54.90% → 54.90% (+0.00 pp) |
| FIIs | 17.3% | 12.55% → 13.55% → 14.48% → 16.35% → 17.26% | 12.55% → 17.26% (+4.71 pp) |
| DIIs | 19.6% | 23.55% → 23.16% → 22.24% → 20.64% → 19.58% | 23.55% → 19.58% (-3.97 pp) |
| Government | 0.0% | 0.01% → 0.00% → 0.00% → 0.00% → 0.00% | 0.01% → 0.00% (-0.01 pp) |
| Public | 8.2% | 8.98% → 8.38% → 8.37% → 8.09% → 8.24% | 8.98% → 8.24% (-0.74 pp) |
Columns used: **Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026** from cached screener shareholding table.

## 8. Sector context + closest 3 listed peers

Sector/industry from Screener/batch: **Oil, Gas & Consumable Fuels / Refineries & Marketing**.

| Local peer | Industry | Mcap | Composite score | Relevance |
|---|---|---:|---:|---|
| RELIANCE — Reliance Industries Ltd. | Oil Gas & Consumable Fuels | ₹1,839,340 Cr | 53.62 | same sector |
| ONGC — Oil & Natural Gas Corporation Ltd. | Oil Gas & Consumable Fuels | ₹372,873 Cr | 61.03 | same sector |
| COALINDIA — Coal India Ltd. | Oil Gas & Consumable Fuels | ₹284,995 Cr | 80.47 | same sector |

Peer caveat: Screener peer table itself is not embedded in the cached HTML (only the placeholder is present), so the peer list above uses the local `nifty50_ranked` + `next250_ranked` cache rather than fetching anything.

## 9. Bull / bear / neutral synthesis

**Bull case**
- Composite score 73.76/100 is above the BUY threshold used in this scan.
- Strongest score pillar is promoter at 9.00/9.
- ROCE 22.2 % indicates good capital productivity.
- Dividend yield 2.69 % gives some carry.
- Screener pros are supportive: Company has reduced debt.; Company has a good return on equity (ROE) track record: 3 Years ROE 27.8%.
- F&O eligibility improves execution flexibility for tactical exposure.

**Bear case**
- Main risk is ordinary execution/sector-cycle risk; no major screener con was listed.

**Neutral synthesis:** Neutral stance: size according to score and evidence depth. A BUY call here means accumulate in tranches until the weakest pillar improves.

## 10. Trader proposal — CASH leg

| Decision cell | Proposal |
|---|---|
| Cash call | **BUY** |
| Suggested allocation | 6-8% of ₹1 Cr cash basket |
| Entry plan | Stagger: 50% now around ₹390, 30% on 7-10% pullback (₹351-₹363), 20% after next result. |
| Stop / invalidation | Hard stop around ₹332 (≈15% below CMP) or thesis break. |
| Positioning note | Use cash for the core; futures, where available, are handled separately in Sections 13-14. |

## 11. Deep dive: latest concall + investor presentation

**Documents/text caches read:**
- `data/docs/HINDPETRO/presentation_Jan_2026_Investor-Presentation-Q3-FY-2025-26.txt`
- `data/docs/HINDPETRO/quarterly_AnnPdfOpen.txt`
- `data/docs/HINDPETRO/transcript_Jan_2026_Post%20Earning%20Concall%20Transript%20-%20Q3FY26.txt`

**Doc-grounded evidence:**
- Investor presentation: FY25 PAT was ₹7,365 Cr, revenue from operations ₹4,66,346 Cr, market sales 49.8 MMT, refinery throughput 25.3 MMT and refinery GRM US$5.74/bbl.
- Investor presentation: Apr-Dec 2025 had market sales 38.45 MMT, refinery crude throughput 19.61 MMT and standalone net profit ₹12,274 Cr.
- Q3 FY26 call: management said sales grew 3.1%, refinery utilisation was 103%, and GRM would have been 10.24% absent the Mumbai B-80 contamination impact.
- Q3 FY26 call: standalone Q3 profits were ₹4,072 Cr versus ₹3,023 Cr (+32.6%), and 9M earnings of ₹12,274 Cr were up 206%; management also cited cash generation around ₹25,000 Cr and leverage down to 0.86.
- Q3 FY26 call: refinery/petchem commissioning remained a key execution item; full-capacity refinery ramp was expected by Q1 of the next financial year, with petchem a quarter later.

Doc-adjusted read: the cached documents were used to validate whether the screener score is backed by management disclosures. Where the text cache only contains an exchange wrapper, the analysis explicitly treats that as weaker evidence.

## 12. Final call: BUY / HOLD / SELL

**Rating: BUY.** The score is high enough and the doc evidence supports a staged cash entry, while risk is controlled through tranche sizing and a hard stop.

5+ cited facts used in the decision:
1. Screener/batch: composite score 73.76/100; strongest pillar promoter 9.00/9, weakest pillar growth 12.67/22.
2. Screener top ratios: current price ₹ 390, market cap ₹ 83,074 Cr., P/E 4.60, ROCE 22.2 %, ROE 30.9 %.
3. Screener growth: sales 5y 14.0%, profit 5y 11.0%, TTM profit 167.0%.
4. Screener latest quarter: Mar 2026; sales 114937, net profit 6065, OPM 8%.
5. Screener shareholding: promoter 54.9%, FII 17.3%, DII 19.6% as of Mar 2026.
6. Docs: Investor presentation: FY25 PAT was ₹7,365 Cr, revenue from operations ₹4,66,346 Cr, market sales 49.8 MMT, refinery throughput 25.3 MMT and refinery GRM US$5.74/bbl.
7. Docs: Investor presentation: Apr-Dec 2025 had market sales 38.45 MMT, refinery crude throughput 19.61 MMT and standalone net profit ₹12,274 Cr.
8. Batch F&O: eligible with lot size 2025 / 2025, estimated margin ₹1.58 Lakh.

This is research, not financial advice.

FINAL TRANSACTION PROPOSAL: **BUY**

## 13. F&O instrument card

| Field | Value |
|---|---|
| F&O symbol | HINDPETRO |
| Current / next expiry | MAY-26 / JUN-26 |
| Lot size (current / next) | 2025 / 2025 |
| Last close used | ₹390 |
| Contract value (1 lot) | ₹7.90 Lakh |
| Est. initial margin (~20%) | ₹1.58 Lakh |
| Current futures basis | Not populated in the local batch/quote cache; must be checked live before order entry. |
| Open interest / 4w OI trend | Not populated in the local batch/quote cache; liquidity rating is therefore conservative/unknown. |
| ATM IV | Not populated in the local batch/quote cache; option-premium read unavailable offline. |
| Suggested futures position | 2 lot(s) maximum initially within a ₹5L per-name margin sleeve; keep the rest as MTM buffer. |

### Futures stress test for 1 / 2 / 3 lots

| Lots | Margin used | P&L @ -30% | P&L @ -20% | P&L @ -10% | P&L @ +10% | P&L @ +20% | P&L @ +30% |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | ₹1.58 Lakh | ₹-2.37 Lakh | ₹-1.58 Lakh | ₹-78,975 | ₹78,975 | ₹1.58 Lakh | ₹2.37 Lakh |
| 2 | ₹3.16 Lakh | ₹-4.74 Lakh | ₹-3.16 Lakh | ₹-1.58 Lakh | ₹1.58 Lakh | ₹3.16 Lakh | ₹4.74 Lakh |
| 3 | ₹4.74 Lakh | ₹-7.11 Lakh | ₹-4.74 Lakh | ₹-2.37 Lakh | ₹2.37 Lakh | ₹4.74 Lakh | ₹7.11 Lakh |

Rollover cost estimate: live basis is not cached. A labelled scenario of 0.5% monthly basis would cost about **₹47,385 per lot per year**; replace with actual NSE spread before trading.
Liquidity/notional read: notional is **mid** at ₹7.90 Lakh; because OI is missing locally, treat liquidity as **unknown until live OI confirms >10k lots**.

## 14. Cash-vs-futures decision

| Route | Capital used | Exposure | Best use |
|---|---:|---:|---|
| Pure cash | ₹7.90 Lakh for one-lot equivalent notional | 1× | 6-18 month thesis, no rollover cost, dividend capture |
| Pure futures | ₹1.58 Lakh margin per lot | 1 lot = ₹7.90 Lakh notional | Short tactical window; high MTM discipline required |
| Cash + futures overlay | Cash core + ₹1.58 Lakh margin | 1.5-2× | Event/result trade while retaining long-term core |
| Avoid futures | ₹0 | 0× | Use when call is SELL/HOLD with unresolved earnings or valuation risk |

Recommendation: Use **cash as the core** and at most a small futures overlay after checking live basis/OI. The thesis horizon is longer than one expiry, so repeated rollover should not be the main holding vehicle. This explicitly follows Section 10 cash sizing and Section 13 notional/margin risk.

---

## Appendix: local sources used

- Batch JSON: `data\next250_batches\batch_19.json` entry for `HINDPETRO`; used for score components, F&O fields, top ratios, pros/cons, shareholding and latest-quarter snapshot.
- Screener HTML cache: `data/screener_pages/HINDPETRO.html`; used for top ratios, growth ranges, quarterly history and shareholding trend.
- Cached document text: `data/docs/HINDPETRO/presentation_Jan_2026_Investor-Presentation-Q3-FY-2025-26.txt`.
- Cached document text: `data/docs/HINDPETRO/quarterly_AnnPdfOpen.txt`.
- Cached document text: `data/docs/HINDPETRO/transcript_Jan_2026_Post%20Earning%20Concall%20Transript%20-%20Q3FY26.txt`.
- Shareholding trend: Promoters across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 54.90% → 54.90% → 54.90% → 54.90% → 54.90%.
- Shareholding trend: FIIs across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 12.55% → 13.55% → 14.48% → 16.35% → 17.26%.
- Shareholding trend: DIIs across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 23.55% → 23.16% → 22.24% → 20.64% → 19.58%.
- Shareholding trend: Government across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 0.01% → 0.00% → 0.00% → 0.00% → 0.00%.
- Shareholding trend: Public across Mar 2025 | Jun 2025 | Sep 2025 | Dec 2025 | Mar 2026 = 8.98% → 8.38% → 8.37% → 8.09% → 8.24%.

FINAL TRANSACTION PROPOSAL: **BUY**
