# Next 250 (positions 51-300 by mcap) - BUY basket (100% capital across all BUY-rated stocks)

_Generated: 2026-05-13 22:07_  
_Universe: 250 stocks scanned, **54 BUY-rated** by deep-dive subagents._  
_F&O subset of the BUY list: 49 of 54._  
_Capital base: Rs.100 Lakh (Rs.1.00 Cr) - 100% deployed across BUY names._

## How this list was built

1. **Step A**: built the universe from NSE indices (Next 50 + Midcap 150 + Smallcap 50).
2. **Step A.5**: enriched every stock with F&O lot size and 1-lot contract value/margin (from NSE F&O master CSV). Non-F&O stocks marked accordingly.
3. **Step B**: composite-scored every stock on 8 pillars (Growth, Quality, Valuation, Balance sheet, Institutional, Promoter, Momentum, F&O tradeability) - 100-pt scale.
4. **Step C.5**: pre-fetched concalls + investor presentations + quarterly result PDFs into the local cache.
5. **Step D**: parallel subagents wrote a 14-section deep-dive analysis for each stock (network-locked).
6. **Step E**: applied doc-adjusted score - **BUY +5, HOLD 0, SELL -10** based on each subagent's FINAL TRANSACTION PROPOSAL.
7. **Step G** (this file): filtered to verdict == BUY, allocated 100% of capital across the resulting basket using the score-weighted formula `weight = clip(3 + 9*norm, 3, 12)` then renormalised so total = 100%.

## BUY basket - allocation table

| # | Ticker | Name | Sector | Mcap (Cr) | Base | D | Adj | Alloc | Alloc % | F&O? | Lot | Margin/lot | # Lots | Margin used | Link |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---|
| 1 | `NATIONALUM` | National Aluminium Co. Lt | Metals & Mining | 75,028 | 84.0 | +5 | 89.0 | Rs.3.48L | 3.48% | Y | 1875 | Rs.1.53L | 2 | Rs.3.06L | [md](analyses_topmcap\051_NATIONALUM.md) |
| 2 | `PERSISTENT` | Persistent Systems Ltd. | Information Technolo | 76,395 | 83.1 | +5 | 88.1 | Rs.3.37L | 3.37% | Y | 100 | Rs.0.97L | 3 | Rs.2.91L | [md](analyses_topmcap\052_PERSISTENT.md) |
| 3 | `MCX` | Multi Commodity Exchange  | Financial Services | 81,659 | 80.4 | +5 | 85.4 | Rs.2.99L | 2.99% | Y | 625 | Rs.4.00L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\053_MCX.md) |
| 4 | `BSE` | BSE Ltd. | Financial Services | 158,390 | 80.0 | +5 | 85.0 | Rs.2.94L | 2.94% | Y | 375 | Rs.2.92L | 1 | Rs.2.92L | [md](analyses_topmcap\054_BSE.md) |
| 5 | `CGPOWER` | CG Power and Industrial S | Capital Goods | 133,445 | 79.9 | +5 | 84.9 | Rs.2.92L | 2.92% | Y | 850 | Rs.1.44L | 2 | Rs.2.88L | [md](analyses_topmcap\055_CGPOWER.md) |
| 6 | `NMDC` | NMDC Ltd. | Metals & Mining | 79,214 | 78.9 | +5 | 83.9 | Rs.2.79L | 2.79% | Y | 6750 | Rs.1.22L | 2 | Rs.2.43L | [md](analyses_topmcap\056_NMDC.md) |
| 7 | `WAAREEENER` | Waaree Energies Ltd. | Capital Goods | 88,762 | 78.6 | +5 | 83.6 | Rs.2.74L | 2.74% | Y | 175 | Rs.1.08L | 2 | Rs.2.16L | [md](analyses_topmcap\057_WAAREEENER.md) |
| 8 | `HEROMOTOCO` | Hero MotoCorp Ltd. | Automobile and Auto  | 99,910 | 78.0 | +5 | 83.0 | Rs.2.66L | 2.66% | Y | 150 | Rs.1.50L | 1 | Rs.1.50L | [md](analyses_topmcap\058_HEROMOTOCO.md) |
| 9 | `SOLARINDS` | Solar Industries India Lt | Chemicals | 142,816 | 77.9 | +5 | 82.9 | Rs.2.64L | 2.64% | Y | 50 | Rs.1.58L | 1 | Rs.1.58L | [md](analyses_topmcap\059_SOLARINDS.md) |
| 10 | `PREMIERENE` | Premier Energies Ltd. | Capital Goods | 43,954 | 77.5 | +5 | 82.5 | Rs.2.59L | 2.59% | Y | 575 | Rs.1.11L | 2 | Rs.2.22L | [md](analyses_topmcap\060_PREMIERENE.md) |
| 11 | `LTM` | LTM Ltd. | Information Technolo | 121,233 | 76.7 | +5 | 81.7 | Rs.2.48L | 2.48% | Y | 150 | Rs.1.23L | 2 | Rs.2.45L | [md](analyses_topmcap\061_LTM.md) |
| 12 | `POLYCAB` | Polycab India Ltd. | Capital Goods | 133,775 | 76.5 | +5 | 81.5 | Rs.2.45L | 2.45% | Y | 125 | Rs.2.22L | 1 | Rs.2.22L | [md](analyses_topmcap\062_POLYCAB.md) |
| 13 | `CAMS` | Computer Age Management S | Financial Services | 19,488 | 76.3 | +5 | 81.3 | Rs.2.42L | 2.42% | Y | 750 | Rs.1.18L | 2 | Rs.2.35L | [md](analyses_topmcap\063_CAMS.md) |
| 14 | `CUMMINSIND` | Cummins India Ltd. | Capital Goods | 149,845 | 75.0 | +5 | 80.0 | Rs.2.25L | 2.25% | Y | 200 | Rs.2.16L | 1 | Rs.2.16L | [md](analyses_topmcap\064_CUMMINSIND.md) |
| 15 | `COFORGE` | Coforge Ltd. | Information Technolo | 55,231 | 74.9 | +5 | 79.9 | Rs.2.23L | 2.23% | Y | 375 | Rs.0.96L | 2 | Rs.1.93L | [md](analyses_topmcap\065_COFORGE.md) |
| 16 | `ASHOKLEY` | Ashok Leyland Ltd. | Capital Goods | 89,878 | 74.8 | +5 | 79.8 | Rs.2.22L | 2.22% | Y | 5000 | Rs.1.53L | 1 | Rs.1.53L | [md](analyses_topmcap\066_ASHOKLEY.md) |
| 17 | `NAM-INDIA` | Nippon Life India Asset M | Financial Services | 67,562 | 74.4 | +5 | 79.4 | Rs.2.16L | 2.16% | Y | 625 | Rs.1.32L | 1 | Rs.1.32L | [md](analyses_topmcap\067_NAM-INDIA.md) |
| 18 | `HINDZINC` | Hindustan Zinc Ltd. | Metals & Mining | 282,025 | 73.8 | +5 | 78.8 | Rs.2.08L | 2.08% | Y | 1225 | Rs.1.63L | 1 | Rs.1.63L | [md](analyses_topmcap\068_HINDZINC.md) |
| 19 | `HINDPETRO` | Hindustan Petroleum Corpo | Oil, Gas & Consumabl | 83,074 | 73.8 | +5 | 78.8 | Rs.2.07L | 2.07% | Y | 2025 | Rs.1.58L | 1 | Rs.1.58L | [md](analyses_topmcap\069_HINDPETRO.md) |
| 20 | `BPCL` | Bharat Petroleum Corporat | Oil, Gas & Consumabl | 128,919 | 73.4 | +5 | 78.4 | Rs.2.02L | 2.02% | Y | 1975 | Rs.1.17L | 1 | Rs.1.17L | [md](analyses_topmcap\070_BPCL.md) |
| 21 | `KFINTECH` | Kfin Technologies Ltd. | Financial Services | 14,389 | 73.2 | +5 | 78.2 | Rs.2.00L | 2.00% | Y | 500 | Rs.0.83L | 2 | Rs.1.67L | [md](analyses_topmcap\071_KFINTECH.md) |
| 22 | `PHOENIXLTD` | Phoenix Mills Ltd. | Realty | 62,192 | 73.2 | +5 | 78.2 | Rs.1.99L | 1.99% | Y | 350 | Rs.1.22L | 1 | Rs.1.22L | [md](analyses_topmcap\072_PHOENIXLTD.md) |
| 23 | `ANANDRATHI` | Anand Rathi Wealth Ltd. | Financial Services | 29,504 | 72.3 | +5 | 77.3 | Rs.1.86L | 1.86% | N | - | - | - | - | [md](analyses_topmcap\073_ANANDRATHI.md) |
| 24 | `APLAPOLLO` | APL Apollo Tubes Ltd. | Capital Goods | 52,479 | 72.2 | +5 | 77.2 | Rs.1.85L | 1.85% | Y | 350 | Rs.1.32L | 1 | Rs.1.32L | [md](analyses_topmcap\074_APLAPOLLO.md) |
| 25 | `ZYDUSLIFE` | Zydus Lifesciences Ltd. | Healthcare | 94,500 | 71.7 | +5 | 76.7 | Rs.1.78L | 1.78% | Y | 900 | Rs.1.69L | 1 | Rs.1.69L | [md](analyses_topmcap\075_ZYDUSLIFE.md) |
| 26 | `KALYANKJIL` | Kalyan Jewellers India Lt | Consumer Durables | 35,650 | 71.7 | +5 | 76.7 | Rs.1.78L | 1.78% | Y | 1175 | Rs.0.81L | 2 | Rs.1.62L | [md](analyses_topmcap\076_KALYANKJIL.md) |
| 27 | `DIXON` | Dixon Technologies (India | Consumer Durables | 67,633 | 71.6 | +5 | 76.6 | Rs.1.76L | 1.76% | Y | 50 | Rs.1.11L | 1 | Rs.1.11L | [md](analyses_topmcap\077_DIXON.md) |
| 28 | `KEI` | KEI Industries Ltd. | Capital Goods | 47,016 | 71.5 | +5 | 76.5 | Rs.1.75L | 1.75% | Y | 175 | Rs.1.72L | 1 | Rs.1.72L | [md](analyses_topmcap\078_KEI.md) |
| 29 | `TVSMOTOR` | TVS Motor Company Ltd. | Automobile and Auto  | 176,124 | 71.2 | +5 | 76.2 | Rs.1.71L | 1.71% | Y | 175 | Rs.1.30L | 1 | Rs.1.30L | [md](analyses_topmcap\079_TVSMOTOR.md) |
| 30 | `VBL` | Varun Beverages Ltd. | Fast Moving Consumer | 165,530 | 71.1 | +5 | 76.1 | Rs.1.71L | 1.71% | Y | 1125 | Rs.1.10L | 1 | Rs.1.10L | [md](analyses_topmcap\080_VBL.md) |
| 31 | `KPITTECH` | KPIT Technologies Ltd. | Information Technolo | 19,498 | 71.0 | +5 | 76.0 | Rs.1.69L | 1.69% | Y | 425 | Rs.0.60L | 2 | Rs.1.21L | [md](analyses_topmcap\081_KPITTECH.md) |
| 32 | `ANGELONE` | Angel One Ltd. | Financial Services | 27,132 | 70.8 | +5 | 75.8 | Rs.1.66L | 1.66% | Y | 2500 | Rs.1.49L | 1 | Rs.1.49L | [md](analyses_topmcap\082_ANGELONE.md) |
| 33 | `LUPIN` | Lupin Ltd. | Healthcare | 112,427 | 70.8 | +5 | 75.8 | Rs.1.66L | 1.66% | Y | 425 | Rs.2.09L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\083_LUPIN.md) |
| 34 | `OBEROIRLTY` | Oberoi Realty Ltd. | Realty | 58,836 | 69.8 | +5 | 74.8 | Rs.1.52L | 1.52% | Y | 350 | Rs.1.13L | 1 | Rs.1.13L | [md](analyses_topmcap\084_OBEROIRLTY.md) |
| 35 | `UNOMINDA` | UNO Minda Ltd. | Automobile and Auto  | 65,101 | 69.0 | +5 | 74.0 | Rs.1.41L | 1.41% | Y | 550 | Rs.1.24L | 1 | Rs.1.24L | [md](analyses_topmcap\085_UNOMINDA.md) |
| 36 | `HAL` | Hindustan Aeronautics Ltd | Capital Goods | 309,056 | 69.0 | +5 | 74.0 | Rs.1.40L | 1.40% | Y | 150 | Rs.1.39L | 1 | Rs.1.39L | [md](analyses_topmcap\086_HAL.md) |
| 37 | `MAZDOCK` | Mazagoan Dock Shipbuilder | Capital Goods | 101,471 | 68.4 | +5 | 73.4 | Rs.1.33L | 1.33% | Y | 200 | Rs.1.01L | 1 | Rs.1.01L | [md](analyses_topmcap\087_MAZDOCK.md) |
| 38 | `GODFRYPHLP` | Godfrey Phillips India Lt | Fast Moving Consumer | 37,711 | 68.4 | +5 | 73.4 | Rs.1.33L | 1.33% | Y | 275 | Rs.1.33L | 1 | Rs.1.33L | [md](analyses_topmcap\088_GODFRYPHLP.md) |
| 39 | `PIIND` | PI Industries Ltd. | Chemicals | 46,341 | 68.4 | +5 | 73.4 | Rs.1.33L | 1.33% | Y | 175 | Rs.1.07L | 1 | Rs.1.07L | [md](analyses_topmcap\089_PIIND.md) |
| 40 | `360ONE` | 360 ONE WAM Ltd. | Financial Services | 43,782 | 68.4 | +5 | 73.4 | Rs.1.33L | 1.33% | Y | 500 | Rs.1.08L | 1 | Rs.1.08L | [md](analyses_topmcap\090_360ONE.md) |
| 41 | `LLOYDSME` | Lloyds Metals And Energy  | Metals & Mining | 98,131 | 68.4 | +5 | 73.4 | Rs.1.32L | 1.32% | N | - | - | - | - | [md](analyses_topmcap\091_LLOYDSME.md) |
| 42 | `BHARATFORG` | Bharat Forge Ltd. | Automobile and Auto  | 93,043 | 68.3 | +5 | 73.3 | Rs.1.31L | 1.31% | Y | 500 | Rs.1.95L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\092_BHARATFORG.md) |
| 43 | `NBCC` | NBCC (India) Ltd. | Construction | 25,604 | 68.3 | +5 | 73.3 | Rs.1.31L | 1.31% | Y | 6500 | Rs.1.23L | 1 | Rs.1.23L | [md](analyses_topmcap\093_NBCC.md) |
| 44 | `INDUSTOWER` | Indus Towers Ltd. | Telecommunication | 109,022 | 67.8 | +5 | 72.8 | Rs.1.25L | 1.25% | Y | 1700 | Rs.1.40L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\094_INDUSTOWER.md) |
| 45 | `LODHA` | Lodha Developers Ltd. | Realty | 87,298 | 67.6 | +5 | 72.6 | Rs.1.21L | 1.21% | Y | 450 | Rs.0.79L | 1 | Rs.0.79L | [md](analyses_topmcap\095_LODHA.md) |
| 46 | `NATCOPHARM` | NATCO Pharma Ltd. | Healthcare | 20,993 | 67.3 | +5 | 72.3 | Rs.1.17L | 1.17% | N | - | - | - | - | [md](analyses_topmcap\096_NATCOPHARM.md) |
| 47 | `BLUESTARCO` | Blue Star Ltd. | Consumer Durables | 33,521 | 67.3 | +5 | 72.3 | Rs.1.17L | 1.17% | Y | 325 | Rs.1.06L | 1 | Rs.1.06L | [md](analyses_topmcap\097_BLUESTARCO.md) |
| 48 | `OFSS` | Oracle Financial Services | Information Technolo | 77,743 | 67.2 | +5 | 72.2 | Rs.1.16L | 1.16% | Y | 75 | Rs.1.34L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\098_OFSS.md) |
| 49 | `ADANIPOWER` | Adani Power Ltd. | Power | 412,501 | 66.5 | +5 | 71.5 | Rs.1.07L | 1.07% | Y | 3550 | Rs.1.52L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\099_ADANIPOWER.md) |
| 50 | `SONACOMS` | Sona BLW Precision Forgin | Automobile and Auto  | 36,793 | 66.3 | +5 | 71.3 | Rs.1.03L | 1.03% | Y | 1225 | Rs.1.45L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\100_SONACOMS.md) |
| 51 | `JSL` | Jindal Stainless Ltd. | Metals & Mining | 59,762 | 66.1 | +5 | 71.1 | Rs.1.00L | 1.00% | N | - | - | - | - | [md](analyses_topmcap\101_JSL.md) |
| 52 | `LICI` | Life Insurance Corporatio | Financial Services | 497,936 | 65.3 | +5 | 70.3 | Rs.0.90L | 0.90% | Y | 700 | Rs.1.10L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\102_LICI.md) |
| 53 | `TORNTPHARM` | Torrent Pharmaceuticals L | Healthcare | 145,451 | 65.2 | +5 | 70.2 | Rs.0.89L | 0.89% | Y | 125 | Rs.1.07L | 0 (1 lot > alloc!) | Rs.0.00L | [md](analyses_topmcap\103_TORNTPHARM.md) |
| 54 | `APARINDS` | Apar Industries Ltd. | Capital Goods | 49,955 | 65.1 | +5 | 70.1 | Rs.0.87L | 0.87% | N | - | - | - | - | [md](analyses_topmcap\104_APARINDS.md) |

**Summary:**  
- Total allocation deployed: Rs.100.00L of Rs.100.00L  (100.0%)  
- BUY positions: **54** (F&O eligible: 49, cash-only: 5)  
- Total estimated initial margin if all F&O legs are taken at 1 lot per allocation: Rs.66.79L  

## Sector mix

| Sector | # Stocks | Allocation | % of basket |
|---|---:|---:|---:|
| Capital Goods | 11 | Rs.22.37L | 22.4% |
| Financial Services | 9 | Rs.18.24L | 18.2% |
| Information Technology | 5 | Rs.10.93L | 10.9% |
| Metals & Mining | 5 | Rs.10.68L | 10.7% |
| Automobile and Auto Components | 5 | Rs.8.12L | 8.1% |
| Healthcare | 4 | Rs.5.50L | 5.5% |
| Consumer Durables | 3 | Rs.4.72L | 4.7% |
| Realty | 3 | Rs.4.72L | 4.7% |
| Oil, Gas & Consumable Fuels | 2 | Rs.4.09L | 4.1% |
| Chemicals | 2 | Rs.3.97L | 4.0% |
| Fast Moving Consumer Goods | 2 | Rs.3.04L | 3.0% |
| Construction | 1 | Rs.1.31L | 1.3% |
| Telecommunication | 1 | Rs.1.25L | 1.2% |
| Power | 1 | Rs.1.07L | 1.1% |

## Reading the columns

- **Base**: composite score (0-100) from 8-pillar quick scoring (Step B)
- **D**: doc-evidence delta (+5 BUY, 0 HOLD, -10 SELL) from the subagent's final call
- **Adj**: Base + D - the score this list is sorted by
- **Alloc / Alloc %**: rupee + percent allocation from the basket (formula: `3 + 9*norm`, clipped [3,12], renormalised so basket sums to 100%)
- **F&O?**: Y if the stock is in the NSE F&O master, N otherwise
- **Lot / Margin/lot**: NSE lot size and ~20% rule-of-thumb initial margin (SPAN+Exposure) for current expiry; '-' for cash-only names
- **# Lots**: floor(Alloc / Margin/lot) - how many lots the basket allocation supports if you choose the futures route
- **Margin used**: # Lots * Margin/lot - actual margin tied up if the F&O leg is executed at the suggested lot count

## Notes

- This is research, **not** financial advice.
- Per-stock thesis, risks, entry/stop guidance, and the explicit BUY/HOLD/SELL reasoning are in the per-stock MD files linked in the rightmost column.
- The BUY threshold here is the subagent's verdict, not the raw 8-pillar score. A stock with Base=72 (would score BUY by the 65 cutoff) but verdict=HOLD after reading concalls is **excluded** from this basket.
- For non-F&O names, only the equity/cash allocation applies. The Lot / Margin columns are intentionally blank.