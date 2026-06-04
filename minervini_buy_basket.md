# Minervini Stage-2 BUY Basket — 100 % Capital Allocation

**As-of:** 2026-05-22  
**Source screen:** [minervini_stage2_uptrend.md](minervini_stage2_uptrend.md) (86 stocks pass all 8 criteria)  
**Fundamental scorer:** `tools/score_universe.py` (100-pt rubric, run on cached screener.in HTML)  
**Methodology:** see bottom of file.

## 1. Headline

Out of the **86** stocks that pass Minervini's Trend Template, every one was re-scored on a uniform 100-pt fundamental rubric, blended with the Minervini RS rank, and cross-checked against any prior deep-dive verdict. The resulting calls:

| Final verdict | Count | Action |
|---|---:|---|
| **STRONG_BUY** | 28 | Core position — full weight |
| **BUY** | 33 | Standard position |
| **HOLD** | 9 | Watch — wait for either fundamentals to improve or pullback |
| **AVOID** | 16 | Skip despite technical strength — fundamentals or prior research disagree |

**BUY basket = 28 STRONG_BUY + 33 BUY = 61 candidates**, of which **40 get an actual allocation** (the remaining 21 are queued — see §5).

## 2. Top 10 picks (by allocated weight)

| Rank | Ticker | Weight | Sector | RS | Fund | Composite | F&O | Verdict |
|---:|---|---:|---|---:|---:|---:|:---:|---|
| 1 | **NATIONALUM** | **3.14%** | Metals & Mining | 98 | 79.0 | 85.6 | ✓ | STRONG_BUY |
| 2 | **MCX** | **3.06%** | Financial Services | 99 | 76.4 | 84.3 | ✓ | STRONG_BUY |
| 3 | **BSE** | **2.98%** | Financial Services | 97 | 75.0 | 82.7 | ✓ | STRONG_BUY |
| 4 | **CHENNPETRO** | **2.82%** | Oil, Gas & Consumable  | 89 | 74.8 | 79.8 |   | STRONG_BUY |
| 5 | **ANANDRATHI** | **2.79%** | Financial Services | 92 | 72.3 | 79.2 |   | STRONG_BUY |
| 6 | **DSSL** | **2.74%** | Unknown | 98 | 67.6 | 78.2 |   | STRONG_BUY |
| 7 | **CUMMINSIND** | **2.71%** | Capital Goods | 92 | 70.0 | 77.7 | ✓ | STRONG_BUY |
| 8 | **POLYCAB** | **2.71%** | Capital Goods | 89 | 71.5 | 77.6 | ✓ | STRONG_BUY |
| 9 | **LLOYDSME** | **2.67%** | Metals & Mining | 93 | 68.4 | 77.0 |   | STRONG_BUY |
| 10 | **NMDC** | **2.66%** | Metals & Mining | 82 | 73.9 | 76.8 | ✓ | STRONG_BUY |

## 3. Full BUY basket — 40 positions, 100 % capital

| # | Ticker | **Weight** | Sector | RS | Fund | Comp | Verdict | Prior | F&O | Mcap Cr | Why BUY (top pro) | Key risk (top con) |
|---:|---|---:|---|---:|---:|---:|---|---|:---:|---:|---|---|
| 1 | **NATIONALUM** | **3.14%** | Metals & Mining | 98 | 79.0 | 85.6 | STRONG_BUY | BUY | ✓ | 75,028 | Company has reduced debt. | — |
| 2 | **MCX** | **3.06%** | Financial Services | 99 | 76.4 | 84.3 | STRONG_BUY | BUY | ✓ | 81,659 | Company is almost debt free. | Stock is trading at 28.7 times its book value |
| 3 | **BSE** | **2.98%** | Financial Services | 97 | 75.0 | 82.7 | STRONG_BUY | BUY | ✓ | 158,390 | Company is almost debt free. | Stock is trading at 23.7 times its book value |
| 4 | **CHENNPETRO** | **2.82%** | Oil, Gas & Consumabl | 89 | 74.8 | 79.8 | STRONG_BUY | — |   | 15,136 | Company has reduced debt. | — |
| 5 | **ANANDRATHI** | **2.79%** | Financial Services | 92 | 72.3 | 79.2 | STRONG_BUY | BUY |   | 29,504 | Company is almost debt free. | Stock is trading at 29.5 times its book value |
| 6 | **DSSL** | **2.74%** | Unknown | 98 | 67.6 | 78.2 | STRONG_BUY | — |   | — | Company has delivered good profit growth of 66.2% CAGR over last 5 years | Stock is trading at 8.10 times its book value |
| 7 | **CUMMINSIND** | **2.71%** | Capital Goods | 92 | 70.0 | 77.7 | STRONG_BUY | BUY | ✓ | 149,845 | Company has reduced debt. | Stock is trading at 18.8 times its book value |
| 8 | **POLYCAB** | **2.71%** | Capital Goods | 89 | 71.5 | 77.6 | STRONG_BUY | BUY | ✓ | 133,775 | Company is almost debt free. | Stock is trading at 11.1 times its book value |
| 9 | **LLOYDSME** | **2.67%** | Metals & Mining | 93 | 68.4 | 77.0 | STRONG_BUY | BUY |   | 98,131 | Company is expected to give good quarter | Stock is trading at 7.10 times its book value |
| 10 | **NMDC** | **2.66%** | Metals & Mining | 82 | 73.9 | 76.8 | STRONG_BUY | BUY | ✓ | 79,214 | Stock is providing a good dividend yield of 3.63%. | Debtor days have increased from 89.5 to 118 days. |
| 11 | **COALINDIA** | **2.66%** | Oil, Gas & Consumabl | 79 | 75.5 | 76.7 | BUY | BUY | ✓ | 284,995 | Stock is providing a good dividend yield of 5.73%. | — |
| 12 | **GESHIP** | **2.65%** | Services | 95 | 66.6 | 76.5 | STRONG_BUY | — |   | 23,800 | Company has reduced debt. | The company has delivered a poor sales growth of 10.2% over past five years. |
| 13 | **HINDZINC** | **2.64%** | Metals & Mining | 90 | 68.8 | 76.2 | STRONG_BUY | BUY | ✓ | 282,025 | Company has reduced debt. | Stock is trading at 12.5 times its book value |
| 14 | **NATCOPHARM** | **2.62%** | Healthcare | 92 | 67.3 | 75.9 | STRONG_BUY | BUY |   | 20,993 | Company has reduced debt. | — |
| 15 | **NAM-INDIA** | **2.62%** | Financial Services | 88 | 69.4 | 75.9 | STRONG_BUY | BUY | ✓ | 67,562 | Company is almost debt free. | Stock is trading at 14.5 times its book value |
| 16 | **APARINDS** | **2.60%** | Capital Goods | 95 | 65.1 | 75.6 | STRONG_BUY | BUY |   | 49,955 | Company has delivered good profit growth of 43.4% CAGR over last 5 years | Stock is trading at 10.3 times its book value |
| 17 | **RRKABEL** | **2.56%** | Capital Goods | 95 | 63.8 | 74.7 | STRONG_BUY | — |   | 22,062 | Company is expected to give good quarter | Stock is trading at 8.56 times its book value |
| 18 | **KEI** | **2.54%** | Capital Goods | 89 | 66.5 | 74.3 | STRONG_BUY | BUY | ✓ | 47,016 | Company is almost debt free. | Stock is trading at 7.06 times its book value |
| 19 | **ADANIPOWER** | **2.52%** | Power | 97 | 61.5 | 73.9 | STRONG_BUY | BUY | ✓ | 412,501 | Company has a good return on equity (ROE) track record: 3 Years ROE 31.8% | Though the company is reporting repeated profits, it is not paying out dividend |
| 20 | **HINDALCO** | **2.51%** | Metals & Mining | 94 | 63.0 | 73.9 | STRONG_BUY | BUY | ✓ | 241,080 | composite 74 \| fund 63 \| RS 94 | Company has a low return on equity of 12.1% over last 3 years. |
| 21 | **ANGELONE** | **2.50%** | Financial Services | 88 | 65.8 | 73.6 | STRONG_BUY | BUY | ✓ | 27,132 | Company has a good return on equity (ROE) track record: 3 Years ROE 25.1% | Promoter holding has decreased over last 3 years: -9.68% |
| 22 | **BHARATFORG** | **2.47%** | Automobile and Auto  | 91 | 63.3 | 73.0 | STRONG_BUY | BUY | ✓ | 93,043 | Company has delivered good profit growth of 39.8% CAGR over last 5 years | Stock is trading at 9.71 times its book value |
| 23 | **BAJAJ-AUTO** | **2.41%** | Automobile and Auto  | 78 | 68.4 | 71.8 | BUY | BUY | ✓ | 287,198 | Company has a good return on equity (ROE) track record: 3 Years ROE 26.3% | Stock is trading at 7.39 times its book value |
| 24 | **SYRMA** | **2.41%** | Capital Goods | 94 | 59.8 | 71.8 | STRONG_BUY | — |   | 20,083 | Company has reduced debt. | Stock is trading at 7.13 times its book value |
| 25 | **ADANIPORTS** | **2.40%** | Services | 85 | 64.5 | 71.7 | STRONG_BUY | BUY | ✓ | 400,192 | Company has delivered good profit growth of 21.0% CAGR over last 5 years | Stock is trading at 4.17 times its book value |
| 26 | **KIRLOSENG** | **2.40%** | Capital Goods | 96 | 58.6 | 71.7 | STRONG_BUY | — |   | 24,287 | Company has delivered good profit growth of 25.4% CAGR over last 5 years | Stock is trading at 6.71 times its book value |
| 27 | **CRAFTSMAN** | **2.36%** | Automobile and Auto  | 88 | 61.6 | 70.8 | STRONG_BUY | — |   | 20,747 | Company is expected to give good quarter | Company has a low return on equity of 13.3% over last 3 years. |
| 28 | **STAR** | **2.36%** | Unknown | 92 | 59.4 | 70.8 | STRONG_BUY | — |   | — | Company has reduced debt. | Stock is trading at 3.68 times its book value |
| 29 | **USHAMART** | **2.35%** | Capital Goods | 81 | 65.1 | 70.7 | STRONG_BUY | — |   | 14,541 | Company has reduced debt. | The company has delivered a poor sales growth of 12.0% over past five years. |
| 30 | **HSCL** | **2.33%** | Chemicals | 87 | 61.4 | 70.3 | STRONG_BUY | HOLD |   | 31,234 | Company has delivered good profit growth of 73.8% CAGR over last 5 years | — |
| 31 | **SCI** | **2.24%** | Services | 93 | 55.2 | 68.5 | BUY | — |   | 14,733 | Company has been maintaining a healthy dividend payout of 18.4% | The company has delivered a poor sales growth of 9.31% over past five years. |
| 32 | **NAVINFLUOR** | **2.23%** | Chemicals | 90 | 56.3 | 68.1 | BUY | HOLD |   | 35,472 | Company is expected to give good quarter | Stock is trading at 8.91 times its book value |
| 33 | **SONACOMS** | **2.21%** | Automobile and Auto  | 80 | 61.3 | 67.8 | BUY | BUY | ✓ | 36,793 | Company is almost debt free. | Promoter holding has decreased over last 3 years: -4.98% |
| 34 | **ABSLAMC** | **2.20%** | Financial Services | 87 | 57.0 | 67.5 | BUY | — |   | 29,374 | Company is almost debt free. | Stock is trading at 7.23 times its book value |
| 35 | **TATASTEEL** | **2.20%** | Metals & Mining | 81 | 60.3 | 67.5 | BUY | BUY | ✓ | 274,163 | Company has been maintaining a healthy dividend payout of 26.8% | Stock is trading at 2.89 times its book value |
| 36 | **MAHABANK** | **2.19%** | Financial Services | 91 | 54.7 | 67.4 | BUY | HOLD |   | 61,462 | Company has delivered good profit growth of 65.2% CAGR over last 5 years | Company has low interest coverage ratio. |
| 37 | **TORNTPHARM** | **2.18%** | Healthcare | 80 | 60.2 | 67.2 | BUY | BUY | ✓ | 145,451 | Company has reduced debt. | Stock is trading at 17.2 times its book value |
| 38 | **RADICO** | **2.16%** | Fast Moving Consumer | 86 | 56.5 | 66.8 | BUY | HOLD |   | 46,252 | Company has reduced debt. | Stock is trading at 13.9 times its book value |
| 39 | **BHEL** | **2.11%** | Capital Goods | 97 | 48.9 | 65.7 | BUY | HOLD | ✓ | 140,641 | Company has delivered good profit growth of 21.0% CAGR over last 5 years | Stock is trading at 5.38 times its book value |
| 40 | **GLENMARK** | **2.09%** | Healthcare | 85 | 54.7 | 65.3 | BUY | HOLD | ✓ | 64,318 | Company is expected to give good quarter | Stock is trading at 6.71 times its book value |

## 4. Sector concentration

| Sector | Weight | # | Tickers |
|---|---:|---:|---|
| Capital Goods | **22.39%** | 9 | `CUMMINSIND`, `POLYCAB`, `APARINDS`, `RRKABEL`, `KEI`, `SYRMA`, `KIRLOSENG`, `USHAMART`, `BHEL` |
| Financial Services | **18.34%** | 7 | `MCX`, `BSE`, `ANANDRATHI`, `NAM-INDIA`, `ANGELONE`, `ABSLAMC`, `MAHABANK` |
| Metals & Mining | **15.82%** | 6 | `NATIONALUM`, `LLOYDSME`, `NMDC`, `HINDZINC`, `HINDALCO`, `TATASTEEL` |
| Automobile and Auto Components | **9.45%** | 4 | `BHARATFORG`, `BAJAJ-AUTO`, `CRAFTSMAN`, `SONACOMS` |
| Services | **7.30%** | 3 | `GESHIP`, `ADANIPORTS`, `SCI` |
| Healthcare | **6.89%** | 3 | `NATCOPHARM`, `TORNTPHARM`, `GLENMARK` |
| Oil, Gas & Consumable Fuels | **5.48%** | 2 | `CHENNPETRO`, `COALINDIA` |
| Unknown | **5.10%** | 2 | `DSSL`, `STAR` |
| Chemicals | **4.56%** | 2 | `HSCL`, `NAVINFLUOR` |
| Power | **2.52%** | 1 | `ADANIPOWER` |
| Fast Moving Consumer Goods | **2.16%** | 1 | `RADICO` |

Sector cap = 35% (rebalancer scales any sector breaching the cap and redistributes pro-rata). Largest is **Capital Goods 22.4%** — the dominant theme of this run is the cap-goods / infra cycle. If you want lower concentration, lower `MAX_SECTOR_PCT` in `tools/build_minervini_basket.py` and rerun.

## 5. BUY candidates dropped (below 1.5% min size) — 21

These passed the BUY threshold but their natural weight was below the minimum so they were excluded to keep the basket tight. They are valid **rotation candidates** — if any allocated name breaks down (loses Stage-2), drop it and slot in the highest-composite name from this queue.

| # | Ticker | Composite | RS | Fund | Sector | Prior | F&O |
|---:|---|---:|---:|---:|---|---|:---:|
| 1 | JBCHEPHARM | 65.2 | 82 | 56.2 | Healthcare | — |   |
| 2 | OIL | 65.0 | 79 | 57.5 | Oil, Gas & Consumable Fu | HOLD | ✓ |
| 3 | MOTHERSON | 64.6 | 86 | 53.1 | Automobile and Auto Comp | HOLD | ✓ |
| 4 | ADANIGREEN | 64.5 | 91 | 50.3 | Power | HOLD | ✓ |
| 5 | ONGC | 64.4 | 80 | 56.0 | Oil, Gas & Consumable Fu | HOLD | ✓ |
| 6 | EMCURE | 63.4 | 88 | 50.2 | Healthcare | — |   |
| 7 | LAURUSLABS | 62.9 | 96 | 45.0 | Healthcare | HOLD | ✓ |
| 8 | AJANTPHARM | 62.2 | 76 | 54.7 | Healthcare | HOLD |   |
| 9 | NYKAA | 62.1 | 77 | 54.0 | Consumer Services | HOLD | ✓ |
| 10 | J&KBANK | 62.0 | 91 | 46.4 | Financial Services | — |   |
| 11 | HONASA | 61.9 | 91 | 46.2 | Fast Moving Consumer Goo | — |   |
| 12 | GRANULES | 61.4 | 94 | 43.9 | Healthcare | — |   |
| 13 | NESTLEIND | 59.9 | 79 | 49.5 | Fast Moving Consumer Goo | HOLD | ✓ |
| 14 | FINCABLES | 58.7 | 86 | 44.0 | Capital Goods | — |   |
| 15 | GRAPHITE | 58.2 | 85 | 43.8 | Capital Goods | — |   |
| 16 | AKCAPIT | 56.9 | 87 | 40.6 | Unknown | — |   |
| 17 | JSWSTEEL | 56.9 | 75 | 47.1 | Metals & Mining | HOLD | ✓ |
| 18 | VTL | 55.9 | 89 | 38.0 | Textiles | — |   |
| 19 | GPIL | 55.8 | 84 | 40.6 | Capital Goods | — |   |
| 20 | SKYGOLD | 55.7 | 93 | 35.6 | Unknown | — |   |
| 21 | GMDCLTD | 55.5 | 93 | 35.4 | Metals & Mining | — |   |

## 6. F&O-tradeable subset — 21 of 40

Per the user's standing preference, futures are the primary instrument. The F&O-eligible subset of the BUY basket carries **53.3% of the basket weight**. If you want a **100% F&O basket**, scale these up by `100/53.3` = 1.88x and apply the same caps.

| # | Ticker | Cash weight | F&O scaled | RS | Sector |
|---:|---|---:|---:|---:|---|
| 1 | **NATIONALUM** | 3.14% | **5.88%** | 98 | Metals & Mining |
| 2 | **MCX** | 3.06% | **5.75%** | 99 | Financial Services |
| 3 | **BSE** | 2.98% | **5.59%** | 97 | Financial Services |
| 4 | **CUMMINSIND** | 2.71% | **5.09%** | 92 | Capital Goods |
| 5 | **POLYCAB** | 2.71% | **5.08%** | 89 | Capital Goods |
| 6 | **NMDC** | 2.66% | **4.99%** | 82 | Metals & Mining |
| 7 | **COALINDIA** | 2.66% | **4.99%** | 79 | Oil, Gas & Consumable  |
| 8 | **HINDZINC** | 2.64% | **4.94%** | 90 | Metals & Mining |
| 9 | **NAM-INDIA** | 2.62% | **4.91%** | 88 | Financial Services |
| 10 | **KEI** | 2.54% | **4.76%** | 89 | Capital Goods |
| 11 | **ADANIPOWER** | 2.52% | **4.72%** | 97 | Power |
| 12 | **HINDALCO** | 2.51% | **4.72%** | 94 | Metals & Mining |
| 13 | **ANGELONE** | 2.50% | **4.69%** | 88 | Financial Services |
| 14 | **BHARATFORG** | 2.47% | **4.63%** | 91 | Automobile and Auto Co |
| 15 | **BAJAJ-AUTO** | 2.41% | **4.51%** | 78 | Automobile and Auto Co |
| 16 | **ADANIPORTS** | 2.40% | **4.51%** | 85 | Services |
| 17 | **SONACOMS** | 2.21% | **4.15%** | 80 | Automobile and Auto Co |
| 18 | **TATASTEEL** | 2.20% | **4.12%** | 81 | Metals & Mining |
| 19 | **TORNTPHARM** | 2.18% | **4.09%** | 80 | Healthcare |
| 20 | **BHEL** | 2.11% | **3.96%** | 97 | Capital Goods |
| 21 | **GLENMARK** | 2.09% | **3.92%** | 85 | Healthcare |

## 7. HOLD — 9  (watch only, no allocation)

| # | Ticker | Composite | RS | Fund | Prior | Sector | Reason |
|---:|---|---:|---:|---:|---|---|---|
| 1 | RBLBANK | 55.0 | 82 | 40.5 | HOLD | Financial Services | Borderline — needs one quarter to confirm |
| 2 | ANURAS | 54.2 | 83 | 38.8 | — | Chemicals | Borderline — needs one quarter to confirm |
| 3 | HFCL | 54.0 | 99 | 29.7 | — | Telecommunication | Borderline — needs one quarter to confirm |
| 4 | TIMKEN | 53.1 | 84 | 36.4 | — | Capital Goods | Borderline — needs one quarter to confirm |
| 5 | ZYDUSWELL | 50.2 | 85 | 31.4 | — | Fast Moving Consumer G | Borderline — needs one quarter to confirm |
| 6 | ATHERENERG | 48.8 | 98 | 22.3 | — | Automobile and Auto Co | Moderate fundamentals despite Stage-2 |
| 7 | AARTIIND | 47.6 | 72 | 34.5 | — | Chemicals | Moderate fundamentals despite Stage-2 |
| 8 | DATAPATTNS | 45.3 | 94 | 19.1 | — | Capital Goods | Moderate fundamentals despite Stage-2 |
| 9 | NETWEB | 44.9 | 96 | 17.4 | — | Information Technology | Moderate fundamentals despite Stage-2 |

## 8. AVOID — 16  (Stage-2 technically, but DO NOT BUY)

These names PASS the 8-rule technical screen but have either a prior **SELL** verdict from doc-grounded research or a weak fundamental score. In Minervini's framework these are "late stage" or "fakeout" moves — momentum-chasing them is high-risk. Each is annotated with the failure reason.

| # | Ticker | Comp | RS | Fund | Prior | Sector | Why AVOID |
|---:|---|---:|---:|---:|---|---|---|
| 1 | WELCORP | 65.5 | 96 | 49.0 | SELL | Capital Goods | Prior doc-grounded research flagged SELL |
| 2 | NLCINDIA | 62.2 | 93 | 45.6 | SELL | Power | Prior doc-grounded research flagged SELL |
| 3 | SAILIFE | 61.3 | 88 | 46.9 | SELL | Healthcare | Prior doc-grounded research flagged SELL |
| 4 | ADANIENSOL | 60.8 | 95 | 42.4 | SELL | Power | Prior doc-grounded research flagged SELL |
| 5 | AUROPHARMA | 59.1 | 86 | 44.5 | SELL | Healthcare | Prior doc-grounded research flagged SELL |
| 6 | ASTERDM | 57.9 | 84 | 43.8 | SELL | Healthcare | Prior doc-grounded research flagged SELL |
| 7 | FEDERALBNK | 57.9 | 82 | 44.8 | SELL | Financial Services | Prior doc-grounded research flagged SELL |
| 8 | SAIL | 56.9 | 95 | 36.5 | SELL | Metals & Mining | Prior doc-grounded research flagged SELL |
| 9 | AIAENG | 56.7 | 75 | 46.9 | SELL | Capital Goods | Prior doc-grounded research flagged SELL |
| 10 | SIEMENS | 55.7 | 82 | 41.6 | SELL | Capital Goods | Prior doc-grounded research flagged SELL |
| 11 | ABB | 54.8 | 84 | 39.1 | SELL | Capital Goods | Prior doc-grounded research flagged SELL |
| 12 | JINDALSTEL | 53.5 | 74 | 42.5 | SELL | Metals & Mining | Prior doc-grounded research flagged SELL |
| 13 | GVT&D | 50.7 | 98 | 25.2 | SELL | Capital Goods | Prior doc-grounded research flagged SELL |
| 14 | AUBANK | 50.0 | 77 | 35.5 | SELL | Financial Services | Prior doc-grounded research flagged SELL |
| 15 | POWERINDIA | 49.7 | 99 | 23.2 | SELL | Capital Goods | Prior doc-grounded research flagged SELL |
| 16 | KARURVYSYA | 39.6 | 78 | 18.9 | SELL | Financial Services | Prior doc-grounded research flagged SELL |

---

## 9. Methodology

### Step A — Technical screen (already done)
All 512 researched tickers were filtered through Mark Minervini's 8-rule Trend Template. **86** pass all 8. See [minervini_stage2_uptrend.md](minervini_stage2_uptrend.md).

### Step B — Fundamentals scoring (this run)
Every one of the 86 was re-scored on the existing 100-pt rubric (`tools/score_universe.py`) which weights:

| Pillar | Max pts | What it measures |
|---|---:|---|
| Growth | 22 | Sales 5y CAGR + Profit 5y CAGR + TTM PAT YoY |
| Quality | 18 | ROCE + ROE 5y avg + pros-cons net count |
| Valuation | 13 | PEG-style P/E vs growth + P/B + Dividend Yield |
| Balance sheet | 10 | Operating margin + dividend payout sustainability |
| Institutional | 9 | FII + DII level vs 30% baseline |
| Promoter | 9 | Holding % (40-75% sweet spot) |
| Momentum (price) | 9 | 1y + 3y stock CAGR (consistency-weighted) |
| F&O tradeability | 10 | Eligible + lot + contract value |

### Step C — Composite and verdict

`composite = 0.65 × fundamental_score + 0.35 × RS_rank`

| Composite | RS | Prior verdict | → Final |
|---|---|---|---|
| ≥ 70 | ≥ 80 | not SELL | **STRONG_BUY** |
| ≥ 55 | any | not SELL | **BUY** |
| ≥ 40 | any | any | **HOLD** |
| < 40 | any | any | **AVOID** |
| any | any | SELL (prior) | **AVOID** (unless very high tech) |

### Step D — Allocation

1. **Weight = composite ^ 1.5** — convexity slightly amplifies the leaders. 
2. Normalise to sum to 100%. 
3. Cap any single position at **8%** (excess redistributed). 
4. Cap any sector at **35%** (sector scaled down + redistributed to other sectors pro-rata). 
5. Drop positions < **1.5%** (rolled into surviving names pro-rata). 
6. Re-cap until stable, then renormalise. 

### Caveats

- **RS is in-universe.** A rank of 90 means top-10 % of the 487 stocks we have price data for, not pan-NSE.
- **Fundamentals are HTML-scraped from cached screener.in pages.** The cache is from various dates in May 2026. Critical data points (latest quarter, latest concall) should be verified before a large buy.
- **The basket is technicals-led.** It deliberately blends in fundamentals to filter out momentum fakeouts, but it is NOT a long-term value basket. The Minervini framework assumes you will exit any name that breaks Stage 2 (price falls below 50-DMA or 200-DMA starts rolling over), regardless of fundamentals.
- **No stop-losses computed here.** For each name, use ATR(20) × 2 below entry or the 50-DMA, whichever is tighter. See `tools/add_technical_levels.py` for an automated pass.
- **F&O sizing not done here.** This basket is cash equity. For a leveraged F&O version, see section 6 — or use `tools/enrich_fno.py` to add lot/margin/expiry data.

### Re-run
```
# 1. Refresh prices + technical screen
python tools\screen_minervini.py
# 2. Re-map verdicts to fresh Stage-2 list
python tools\_map_stage2_verdicts.py
# 3. Re-score + re-allocate basket
python tools\build_minervini_basket.py
# 4. Re-render this report
python tools\_build_minervini_basket_report.py
```