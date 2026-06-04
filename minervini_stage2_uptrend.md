# Minervini Stage-2 Uptrend Screen

**As-of:** 2026-05-22  
**Universe:** 512 researched tickers (`data/minervini_universe.json`)  
**Source data:** yfinance daily OHLCV (adjusted)  

## What this screen checks (Mark Minervini, *Trade Like a Stock Market Wizard*)

| # | Criterion |
|---|---|
| 1 | Price > **150-DMA** AND > **200-DMA** |
| 2 | **150-DMA > 200-DMA** |
| 3 | 200-DMA trending up **≥ 1 month** (bonus column = ≥ 4 months) |
| 4 | **50-DMA > 150-DMA AND > 200-DMA** |
| 5 | Price > **50-DMA** |
| 6 | Price ≥ **30 %** above 52-week low |
| 7 | Price within **25 %** of 52-week high |
| 8 | **RS rank ≥ 70** (IBD-style weighted return, percentile within this universe) |

PASS = all 8 satisfied. Stocks here are in a textbook **Stage 2 uptrend** on the daily chart and are valid Minervini watch-list candidates.

## Headline numbers

- **86** stocks pass all 8 criteria (Stage 2 confirmed)
- **30** stocks miss by exactly one (watchlist)
- **25** stocks excluded (insufficient history / delisted / non-NSE id)
- **39** of the 86 Stage-2 names are **F&O-eligible** (lot tradeable)

### Top-10 by RS rank (Stage 2 pass)

| # | Ticker | RS | Sector | 12m return | % below 52w high |
|---:|---|---:|---|---:|---:|
| 1 | **MCX** | 99 | Financial Services | 153% | 5% |
| 2 | **HFCL** | 99 | Telecommunication | 65% | 3% |
| 3 | **POWERINDIA** | 99 | Capital Goods | 122% | 2% |
| 4 | **ATHERENERG** | 98 | Automobile and Auto Comp | 182% | 9% |
| 5 | **GVT&D** | 98 | Capital Goods | 164% | -0% |
| 6 | **NATIONALUM** | 98 | Metals & Mining | 135% | 7% |
| 7 | **DSSL** | 98 |  | 53% | -0% |
| 8 | **ADANIPOWER** | 97 | Power | 95% | 5% |
| 9 | **BSE** | 97 | Financial Services | 69% | 1% |
| 10 | **BHEL** | 97 | Capital Goods | 68% | 1% |

### Stage-2 sector breakdown

| Sector | Count |
|---|---:|
| Capital Goods | 20 |
| Financial Services | 12 |
| Healthcare | 11 |
| Metals & Mining | 10 |
| Automobile and Auto Components | 6 |
| Unknown | 4 |
| Power | 4 |
| Fast Moving Consumer Goods | 4 |
| Chemicals | 4 |
| Oil, Gas & Consumable Fuels | 4 |
| Services | 3 |
| Telecommunication | 1 |
| Information Technology | 1 |
| Textiles | 1 |
| Consumer Services | 1 |

## Stage-2 uptrend — all 86 names (sorted by RS rank desc)

| # | Ticker | Sector | Mcap Cr | F&O | Price | 50-DMA | 150-DMA | 200-DMA | % above 52w lo | % below 52w hi | 3m ret | 12m ret | **RS** | 200-DMA 4m↑ | Deep-dive MD |
|---:|---|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---|
| 1 | MCX | Financial Services | 81,659 | ✓ | 3269.90 | 2816 | 2384 | 2184 | 159% | 5% | 43% | 153% | **99** |  | [053_MCX.md](analyses_topmcap/053_MCX.md) |
| 2 | HFCL | Telecommunication | 22,645 |  | 148.21 | 101 | 80 | 79 | 143% | 3% | 106% | 65% | **99** |  | — |
| 3 | POWERINDIA | Capital Goods | — | ✓ | 35555.00 | 29342 | 23160 | 22224 | 124% | 2% | 55% | 122% | **99** |  | [281_POWERINDIA.md](analyses_topmcap/281_POWERINDIA.md) |
| 4 | ATHERENERG | Automobile and Auto Co | — |  | 883.80 | 847 | 737 | 678 | 188% | 9% | 22% | 182% | **98** |  | — |
| 5 | GVT&D | Capital Goods | 111,403 |  | 4849.50 | 4139 | 3467 | 3319 | 171% | -0% | 33% | 164% | **98** |  | [282_GVT&D.md](analyses_topmcap/282_GVT&D.md) |
| 6 | NATIONALUM | Metals & Mining | 75,028 | ✓ | 409.25 | 403 | 335 | 300 | 139% | 7% | 21% | 135% | **98** |  | [051_NATIONALUM.md](analyses_topmcap/051_NATIONALUM.md) |
| 7 | DSSL |  | — |  | 1734.40 | 1097 | 994 | 988 | 121% | -0% | 80% | 53% | **98** |  | — |
| 8 | ADANIPOWER | Power | 412,501 | ✓ | 219.32 | 190 | 161 | 154 | 107% | 5% | 52% | 95% | **97** |  | [099_ADANIPOWER.md](analyses_topmcap/099_ADANIPOWER.md) |
| 9 | BSE | Financial Services | 158,390 | ✓ | 4193.80 | 3400 | 2951 | 2782 | 106% | 1% | 53% | 69% | **97** |  | [054_BSE.md](analyses_topmcap/054_BSE.md) |
| 10 | BHEL | Capital Goods | 140,641 | ✓ | 408.55 | 321 | 286 | 271 | 96% | 1% | 55% | 68% | **97** |  | [163_BHEL.md](analyses_topmcap/163_BHEL.md) |
| 11 | LAURUSLABS | Healthcare | 69,039 | ✓ | 1343.50 | 1121 | 1048 | 1004 | 128% | 1% | 33% | 122% | **96** |  | [188_LAURUSLABS.md](analyses_topmcap/188_LAURUSLABS.md) |
| 12 | NETWEB | Information Technology | — |  | 3851.30 | 3642 | 3456 | 3314 | 124% | 13% | 24% | 110% | **96** |  | — |
| 13 | KIRLOSENG | Capital Goods | 24,287 |  | 1671.00 | 1554 | 1295 | 1199 | 102% | 4% | 17% | 88% | **96** |  | — |
| 14 | WELCORP | Capital Goods | 35,677 |  | 1277.50 | 1067 | 904 | 896 | 77% | 7% | 58% | 63% | **96** |  | [194_WELCORP.md](analyses_topmcap/194_WELCORP.md) |
| 15 | GESHIP | Services | 23,800 |  | 1666.10 | 1470 | 1247 | 1177 | 88% | 3% | 27% | 78% | **95** |  | — |
| 16 | APARINDS | Capital Goods | 49,955 |  | 12782.00 | 11234 | 9660 | 9353 | 83% | 1% | 34% | 64% | **95** |  | [104_APARINDS.md](analyses_topmcap/104_APARINDS.md) |
| 17 | ADANIENSOL | Power | 158,341 | ✓ | 1367.90 | 1188 | 1048 | 993 | 81% | 5% | 36% | 50% | **95** |  | [207_ADANIENSOL.md](analyses_topmcap/207_ADANIENSOL.md) |
| 18 | SAIL | Metals & Mining | 83,194 | ✓ | 201.21 | 172 | 153 | 147 | 72% | 0% | 28% | 67% | **95** |  | [241_SAIL.md](analyses_topmcap/241_SAIL.md) |
| 19 | RRKABEL | Capital Goods | 22,062 |  | 1947.60 | 1566 | 1464 | 1409 | 67% | 4% | 38% | 49% | **95** |  | [MB_RRKABEL.md](analyses_topmcap/MB_RRKABEL.md) |
| 20 | SYRMA | Capital Goods | 20,083 |  | 1038.85 | 912 | 826 | 815 | 107% | 7% | 20% | 99% | **94** |  | [MB_SYRMA.md](analyses_topmcap/MB_SYRMA.md) |
| 21 | DATAPATTNS | Capital Goods | — |  | 3969.70 | 3621 | 3052 | 2947 | 82% | 7% | 41% | 42% | **94** |  | — |
| 22 | HINDALCO | Metals & Mining | 241,080 | ✓ | 1109.20 | 995 | 915 | 868 | 77% | -0% | 25% | 70% | **94** |  | [12_HINDALCO.md](analyses_topmcap/12_HINDALCO.md) |
| 23 | GRANULES | Healthcare | 18,643 |  | 751.95 | 666 | 604 | 579 | 71% | 2% | 32% | 49% | **94** |  | — |
| 24 | GMDCLTD | Metals & Mining | 20,726 |  | 651.50 | 635 | 586 | 563 | 91% | 13% | 20% | 86% | **93** |  | — |
| 25 | SCI | Services | 14,733 |  | 316.30 | 279 | 249 | 239 | 86% | 8% | 16% | 78% | **93** |  | — |
| 26 | SKYGOLD |  | — |  | 469.95 | 405 | 361 | 343 | 82% | 13% | 27% | 37% | **93** |  | — |
| 27 | NLCINDIA | Power | 45,163 |  | 344.65 | 297 | 267 | 262 | 58% | 7% | 32% | 49% | **93** |  | [215_NLCINDIA.md](analyses_topmcap/215_NLCINDIA.md) |
| 28 | LLOYDSME | Metals & Mining | 98,131 |  | 1737.30 | 1530 | 1346 | 1345 | 58% | 3% | 48% | 31% | **93** |  | [091_LLOYDSME.md](analyses_topmcap/091_LLOYDSME.md) |
| 29 | ANANDRATHI | Financial Services | 29,504 |  | 3575.50 | 3392 | 3145 | 3068 | 98% | 3% | 19% | 100% | **92** |  | [073_ANANDRATHI.md](analyses_topmcap/073_ANANDRATHI.md) |
| 30 | CUMMINSIND | Capital Goods | 149,845 | ✓ | 5353.00 | 5008 | 4563 | 4390 | 85% | 1% | 16% | 81% | **92** |  | [064_CUMMINSIND.md](analyses_topmcap/064_CUMMINSIND.md) |
| 31 | STAR |  | — |  | 1153.20 | 1020 | 931 | 912 | 68% | 1% | 31% | 69% | **92** |  | [05_STAR.md](analyses/05_STAR.md) |
| 32 | NATCOPHARM | Healthcare | 20,993 |  | 1169.70 | 1075 | 940 | 920 | 48% | 3% | 32% | 36% | **92** |  | [096_NATCOPHARM.md](analyses_topmcap/096_NATCOPHARM.md) |
| 33 | ADANIGREEN | Power | 225,464 | ✓ | 1362.30 | 1112 | 1033 | 1022 | 76% | 4% | 34% | 34% | **91** |  | [157_ADANIGREEN.md](analyses_topmcap/157_ADANIGREEN.md) |
| 34 | BHARATFORG | Automobile and Auto Co | 93,043 | ✓ | 1897.70 | 1823 | 1594 | 1492 | 72% | 5% | 8% | 51% | **91** |  | [092_BHARATFORG.md](analyses_topmcap/092_BHARATFORG.md) |
| 35 | MAHABANK | Financial Services | 61,462 |  | 80.04 | 73 | 65 | 63 | 61% | 6% | 19% | 53% | **91** |  | [158_MAHABANK.md](analyses_topmcap/158_MAHABANK.md) |
| 36 | HONASA | Fast Moving Consumer G | 12,523 |  | 384.35 | 326 | 298 | 296 | 50% | -0% | 28% | 47% | **91** |  | — |
| 37 | J&KBANK | Financial Services | 15,415 |  | 140.03 | 127 | 112 | 110 | 43% | 1% | 34% | 38% | **91** |  | — |
| 38 | NAVINFLUOR | Chemicals | 35,472 |  | 7125.00 | 6488 | 6103 | 5781 | 68% | -0% | 14% | 68% | **90** |  | [152_NAVINFLUOR.md](analyses_topmcap/152_NAVINFLUOR.md) |
| 39 | HINDZINC | Metals & Mining | 282,025 | ✓ | 632.25 | 576 | 562 | 532 | 55% | 11% | 11% | 46% | **90** |  | [068_HINDZINC.md](analyses_topmcap/068_HINDZINC.md) |
| 40 | CHENNPETRO | Oil, Gas & Consumable  | 15,136 |  | 1016.60 | 1016 | 931 | 874 | 70% | 11% | 16% | 58% | **89** |  | — |
| 41 | POLYCAB | Capital Goods | 133,775 | ✓ | 9263.50 | 7971 | 7710 | 7588 | 60% | -0% | 20% | 53% | **89** |  | [062_POLYCAB.md](analyses_topmcap/062_POLYCAB.md) |
| 42 | VTL | Textiles | 17,671 |  | 610.65 | 571 | 493 | 473 | 58% | 4% | 21% | 20% | **89** |  | — |
| 43 | KEI | Capital Goods | 47,016 | ✓ | 5260.50 | 4655 | 4417 | 4315 | 53% | -0% | 15% | 52% | **89** |  | [078_KEI.md](analyses_topmcap/078_KEI.md) |
| 44 | CRAFTSMAN | Automobile and Auto Co | 20,747 |  | 8702.00 | 7597 | 7365 | 7218 | 69% | 3% | 12% | 63% | **88** |  | — |
| 45 | ANGELONE | Financial Services | 27,132 | ✓ | 339.35 | 281 | 262 | 254 | 62% | 0% | 33% | 24% | **88** |  | [082_ANGELONE.md](analyses_topmcap/082_ANGELONE.md) |
| 46 | EMCURE | Healthcare | 32,495 |  | 1713.60 | 1613 | 1489 | 1464 | 62% | 4% | 17% | 63% | **88** |  | [MB_EMCURE.md](analyses_topmcap/MB_EMCURE.md) |
| 47 | SAILIFE | Healthcare | 23,040 |  | 1113.80 | 1030 | 942 | 923 | 55% | 2% | 20% | 49% | **88** |  | [210_SAILIFE.md](analyses_topmcap/210_SAILIFE.md) |
| 48 | NAM-INDIA | Financial Services | 67,562 | ✓ | 1080.40 | 963 | 910 | 889 | 54% | 2% | 14% | 48% | **88** |  | [067_NAM-INDIA.md](analyses_topmcap/067_NAM-INDIA.md) |
| 49 | AKCAPIT |  | — |  | 1625.75 | 1557 | 1449 | 1356 | 63% | 2% | 3% | 60% | **87** |  | [10_AKCAPIT.md](analyses/10_AKCAPIT.md) |
| 50 | ABSLAMC | Financial Services | 29,374 |  | 1011.70 | 1002 | 869 | 862 | 48% | 7% | 15% | 43% | **87** |  | — |
| 51 | HSCL | Chemicals | 31,234 |  | 587.15 | 520 | 483 | 477 | 39% | 8% | 26% | 27% | **87** |  | [126_HSCL.md](analyses_topmcap/126_HSCL.md) |
| 52 | MOTHERSON | Automobile and Auto Co | 133,388 | ✓ | 136.18 | 121 | 118 | 113 | 51% | 1% | 3% | 39% | **86** |  | [143_MOTHERSON.md](analyses_topmcap/143_MOTHERSON.md) |
| 53 | RADICO | Fast Moving Consumer G | 46,252 |  | 3561.10 | 3085 | 3055 | 3014 | 46% | 1% | 26% | 39% | **86** |  | [151_RADICO.md](analyses_topmcap/151_RADICO.md) |
| 54 | FINCABLES | Capital Goods | 15,764 |  | 1031.20 | 940 | 834 | 834 | 45% | 10% | 26% | 8% | **86** |  | — |
| 55 | AUROPHARMA | Healthcare | 86,949 | ✓ | 1463.50 | 1385 | 1247 | 1205 | 43% | 5% | 23% | 22% | **86** |  | [192_AUROPHARMA.md](analyses_topmcap/192_AUROPHARMA.md) |
| 56 | GLENMARK | Healthcare | 64,318 | ✓ | 2259.10 | 2256 | 2061 | 2047 | 64% | 7% | 11% | 57% | **85** |  | [134_GLENMARK.md](analyses_topmcap/134_GLENMARK.md) |
| 57 | GRAPHITE | Capital Goods | 14,471 |  | 740.60 | 682 | 632 | 610 | 45% | 4% | 10% | 33% | **85** |  | — |
| 58 | ADANIPORTS | Services | 400,192 | ✓ | 1786.90 | 1554 | 1504 | 1471 | 37% | 0% | 14% | 28% | **85** |  | [09_ADANIPORTS.md](analyses_topmcap/09_ADANIPORTS.md) |
| 59 | ZYDUSWELL | Fast Moving Consumer G | 15,563 |  | 490.40 | 476 | 448 | 448 | 31% | 6% | 21% | 34% | **85** |  | — |
| 60 | GPIL | Capital Goods | 19,600 |  | 291.40 | 284 | 265 | 258 | 66% | 5% | 7% | 44% | **84** |  | — |
| 61 | ABB | Capital Goods | 133,572 | ✓ | 6689.50 | 6647 | 5740 | 5593 | 43% | 11% | 15% | 15% | **84** |  | [225_ABB.md](analyses_topmcap/225_ABB.md) |
| 62 | ASTERDM | Healthcare | 38,139 |  | 756.60 | 694 | 651 | 644 | 41% | 1% | 21% | 30% | **84** |  | [226_ASTERDM.md](analyses_topmcap/226_ASTERDM.md) |
| 63 | TIMKEN | Capital Goods | 28,233 |  | 3750.20 | 3450 | 3207 | 3153 | 32% | -0% | 19% | 22% | **84** |  | — |
| 64 | ANURAS | Chemicals | 15,575 |  | 1366.10 | 1304 | 1256 | 1220 | 46% | 1% | 9% | 44% | **83** |  | — |
| 65 | RBLBANK | Financial Services | 20,152 | ✓ | 334.35 | 317 | 313 | 302 | 64% | 3% | 4% | 58% | **82** |  | [218_RBLBANK.md](analyses_topmcap/218_RBLBANK.md) |
| 66 | FEDERALBNK | Financial Services | 73,116 | ✓ | 287.20 | 281 | 268 | 250 | 51% | 4% | -1% | 43% | **82** |  | [190_FEDERALBNK.md](analyses_topmcap/190_FEDERALBNK.md) |
| 67 | JBCHEPHARM | Healthcare | 35,232 |  | 2192.60 | 2071 | 1911 | 1857 | 38% | 1% | 10% | 33% | **82** |  | — |
| 68 | NMDC | Metals & Mining | 79,214 | ✓ | 87.85 | 85 | 80 | 77 | 37% | 6% | 11% | 31% | **82** |  | [056_NMDC.md](analyses_topmcap/056_NMDC.md) |
| 69 | SIEMENS | Capital Goods | 125,773 | ✓ | 3811.70 | 3473 | 3252 | 3228 | 34% | 2% | 20% | 24% | **82** |  | [212_SIEMENS.md](analyses_topmcap/212_SIEMENS.md) |
| 70 | USHAMART | Capital Goods | 14,541 |  | 465.70 | 438 | 438 | 428 | 53% | 3% | 11% | 40% | **81** |  | [09_USHAMART.md](analyses/09_USHAMART.md) |
| 71 | TATASTEEL | Metals & Mining | 274,163 | ✓ | 209.19 | 205 | 191 | 184 | 39% | 5% | 3% | 36% | **81** |  | [16_TATASTEEL.md](analyses_topmcap/16_TATASTEEL.md) |
| 72 | SONACOMS | Automobile and Auto Co | 36,793 | ✓ | 593.75 | 552 | 512 | 492 | 47% | 2% | 12% | 11% | **80** |  | [100_SONACOMS.md](analyses_topmcap/100_SONACOMS.md) |
| 73 | TORNTPHARM | Healthcare | 145,451 | ✓ | 4486.20 | 4259 | 3999 | 3892 | 45% | 1% | 6% | 37% | **80** |  | [103_TORNTPHARM.md](analyses_topmcap/103_TORNTPHARM.md) |
| 74 | ONGC | Oil, Gas & Consumable  | 372,873 | ✓ | 290.00 | 284 | 258 | 250 | 31% | 4% | 9% | 24% | **80** |  | [24_ONGC.md](analyses_topmcap/24_ONGC.md) |
| 75 | OIL | Oil, Gas & Consumable  | 82,494 | ✓ | 499.75 | 478 | 448 | 436 | 32% | 4% | 9% | 21% | **79** |  | [117_OIL.md](analyses_topmcap/117_OIL.md) |
| 76 | NESTLEIND | Fast Moving Consumer G | 283,250 | ✓ | 1423.10 | 1326 | 1290 | 1258 | 31% | 4% | 11% | 19% | **79** |  | [31_NESTLEIND.md](analyses_topmcap/31_NESTLEIND.md) |
| 77 | COALINDIA | Oil, Gas & Consumable  | 284,995 | ✓ | 456.55 | 456 | 418 | 406 | 31% | 5% | 10% | 21% | **79** |  | [01_COALINDIA.md](analyses_topmcap/01_COALINDIA.md) |
| 78 | KARURVYSYA | Financial Services | — |  | 288.05 | 288 | 276 | 261 | 58% | 14% | -11% | 55% | **78** |  | [291_KARURVYSYA.md](analyses_topmcap/291_KARURVYSYA.md) |
| 79 | BAJAJ-AUTO | Automobile and Auto Co | 287,198 | ✓ | 10549.50 | 9667 | 9423 | 9255 | 32% | 2% | 7% | 22% | **78** |  | [06_BAJAJ-AUTO.md](analyses_topmcap/06_BAJAJ-AUTO.md) |
| 80 | NYKAA | Consumer Services | 76,112 | ✓ | 277.25 | 258 | 258 | 252 | 43% | 1% | 2% | 41% | **77** |  | [138_NYKAA.md](analyses_topmcap/138_NYKAA.md) |
| 81 | AUBANK | Financial Services | 77,154 | ✓ | 977.90 | 964 | 956 | 901 | 42% | 8% | -2% | 43% | **77** |  | [243_AUBANK.md](analyses_topmcap/243_AUBANK.md) |
| 82 | AJANTPHARM | Healthcare | 39,029 |  | 3107.50 | 2930 | 2766 | 2709 | 32% | 5% | 5% | 21% | **76** |  | [159_AJANTPHARM.md](analyses_topmcap/159_AJANTPHARM.md) |
| 83 | JSWSTEEL | Metals & Mining | 311,696 | ✓ | 1285.50 | 1221 | 1192 | 1167 | 33% | 1% | 3% | 26% | **75** |  | [36_JSWSTEEL.md](analyses_topmcap/36_JSWSTEEL.md) |
| 84 | AIAENG | Capital Goods | 35,371 |  | 3994.00 | 3803 | 3769 | 3602 | 33% | 3% | 3% | 22% | **75** |  | [211_AIAENG.md](analyses_topmcap/211_AIAENG.md) |
| 85 | JINDALSTEL | Metals & Mining | 126,813 | ✓ | 1209.90 | 1209 | 1124 | 1097 | 37% | 6% | -0% | 25% | **74** |  | [205_JINDALSTEL.md](analyses_topmcap/205_JINDALSTEL.md) |
| 86 | AARTIIND | Chemicals | 17,292 |  | 476.20 | 451 | 411 | 404 | 40% | 7% | 5% | -2% | **72** |  | — |

## Near-miss (7 / 8) — 30 names

| # | Ticker | Sector | Mcap Cr | F&O | Price | 50-DMA | 150-DMA | 200-DMA | % above 52w lo | % below 52w hi | 3m ret | 12m ret | **RS** | 200-DMA 4m↑ | Deep-dive MD |
|---:|---|---|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|---|
| 1 | HINDCOPPER | Metals & Mining | 57,608 |  | 545.75 | 533 | 483 | 430 | 144% | 28% | -1% | 142% | **98** |  | [146_HINDCOPPER.md](analyses_topmcap/146_HINDCOPPER.md) (fails #7) |
| 2 | SCHNEIDER | Capital Goods | — |  | 1307.60 | 1082 | 871 | 873 | 126% | 3% | 54% | 96% | **97** |  | — (fails #2) |
| 3 | IDEA | Telecommunication | 139,004 | ✓ | 13.73 | 10 | 10 | 10 | 123% | -0% | 21% | 104% | **97** |  | [262_IDEA.md](analyses_topmcap/262_IDEA.md) (fails #4) |
| 4 | THERMAX | Capital Goods | 54,151 |  | 4454.60 | 3834 | 3284 | 3292 | 61% | 5% | 46% | 31% | **94** |  | [233_THERMAX.md](analyses_topmcap/233_THERMAX.md) (fails #2) |
| 5 | SEJALLTD |  | — |  | 777.05 | 649 | 742 | 716 | 94% | 21% | 16% | 89% | **90** |  | [03_SEJALLTD.md](analyses/03_SEJALLTD.md) (fails #4) |
| 6 | SOLARINDS | Chemicals | 142,816 | ✓ | 18132.00 | 14927 | 13833 | 13949 | 54% | 1% | 37% | 29% | **90** |  | [059_SOLARINDS.md](analyses_topmcap/059_SOLARINDS.md) (fails #2) |
| 7 | OFSS | Information Technology | 77,743 | ✓ | 9525.00 | 7911 | 7681 | 7851 | 55% | 2% | 43% | 15% | **87** |  | [098_OFSS.md](analyses_topmcap/098_OFSS.md) (fails #2) |
| 8 | CGPOWER | Capital Goods | 133,445 | ✓ | 865.70 | 769 | 707 | 710 | 64% | 1% | 25% | 25% | **86** |  | [055_CGPOWER.md](analyses_topmcap/055_CGPOWER.md) (fails #2) |
| 9 | NEULANDLAB | Healthcare | 21,169 |  | 16693.00 | 14522 | 14923 | 14785 | 51% | 8% | 22% | 49% | **85** |  | [113_NEULANDLAB.md](analyses_topmcap/113_NEULANDLAB.md) (fails #4) |
| 10 | VIJAYA | Healthcare | 12,628 |  | 1227.10 | 1062 | 1022 | 1027 | 42% | 9% | 20% | 35% | **84** |  | [306_VIJAYA.md](analyses_topmcap/306_VIJAYA.md) (fails #2) |
| 11 | ABCAPITAL | Financial Services | 90,305 | ✓ | 357.30 | 335 | 339 | 326 | 67% | 3% | 2% | 66% | **83** |  | [136_ABCAPITAL.md](analyses_topmcap/136_ABCAPITAL.md) (fails #4) |
| 12 | CARBORUNIV | Capital Goods | 20,119 |  | 1056.85 | 907 | 869 | 883 | 41% | 4% | 27% | 8% | **83** |  | — (fails #2) |
| 13 | PNBHOUSING | Financial Services | 27,754 | ✓ | 1059.60 | 927 | 905 | 885 | 41% | 5% | 23% | 1% | **81** |  | [183_PNBHOUSING.md](analyses_topmcap/183_PNBHOUSING.md) (fails #3) |
| 14 | BANDHANBNK | Financial Services | — | ✓ | 194.61 | 177 | 163 | 164 | 44% | 7% | 16% | 15% | **80** |  | [277_BANDHANBNK.md](analyses_topmcap/277_BANDHANBNK.md) (fails #2) |
| 15 | MANAPPURAM | Financial Services | 26,211 | ✓ | 324.10 | 281 | 286 | 284 | 43% | -0% | 6% | 43% | **80** |  | [244_MANAPPURAM.md](analyses_topmcap/244_MANAPPURAM.md) (fails #4) |
| 16 | ACMESOLAR | Power | 17,576 |  | 290.20 | 278 | 251 | 260 | 46% | 9% | 24% | 18% | **79** |  | — (fails #2) |
| 17 | SHRIRAMFIN | Financial Services | 238,609 | ✓ | 941.00 | 971 | 933 | 854 | 66% | 15% | -12% | 40% | **78** |  | [15_SHRIRAMFIN.md](analyses_topmcap/15_SHRIRAMFIN.md) (fails #5) |
| 18 | JINDALSAW | Capital Goods | 14,071 |  | 220.00 | 213 | 186 | 190 | 44% | 11% | 18% | 1% | **78** |  | — (fails #2) |
| 19 | CCL | Fast Moving Consumer G | 14,226 |  | 1064.90 | 1096 | 1008 | 976 | 37% | 12% | 6% | 42% | **78** |  | — (fails #5) |
| 20 | BIOCON | Healthcare | 67,740 | ✓ | 430.25 | 377 | 381 | 375 | 31% | 1% | 13% | 26% | **77** |  | [221_BIOCON.md](analyses_topmcap/221_BIOCON.md) (fails #4) |
| 21 | SAMMAANCAP | Financial Services | 18,724 | ✓ | 161.46 | 146 | 152 | 148 | 40% | 15% | 10% | 28% | **76** |  | — (fails #4) |
| 22 | HEG | Capital Goods | 11,332 |  | 587.70 | 578 | 557 | 545 | 27% | 12% | 12% | 12% | **75** |  | — (fails #6) |
| 23 | NTPC | Power | 378,510 | ✓ | 388.65 | 388 | 356 | 349 | 23% | 5% | 6% | 16% | **74** |  | [21_NTPC.md](analyses_topmcap/21_NTPC.md) (fails #6) |
| 24 | SARDAEN | Metals & Mining | 20,042 |  | 568.35 | 556 | 526 | 537 | 34% | 9% | 11% | 21% | **72** |  | [311_SARDAEN.md](analyses_topmcap/311_SARDAEN.md) (fails #2) |
| 25 | IPCALAB | Healthcare | 38,143 |  | 1602.10 | 1534 | 1461 | 1438 | 26% | 3% | 7% | 15% | **72** |  | [200_IPCALAB.md](analyses_topmcap/200_IPCALAB.md) (fails #6) |
| 26 | STARHEALTH | Financial Services | — |  | 522.85 | 490 | 476 | 469 | 25% | 2% | 9% | 17% | **72** |  | — (fails #6) |
| 27 | MARICO | Fast Moving Consumer G | 108,116 | ✓ | 824.45 | 779 | 757 | 747 | 21% | 2% | 6% | 16% | **71** |  | [114_MARICO.md](analyses_topmcap/114_MARICO.md) (fails #6) |
| 28 | INDUSTOWER | Telecommunication | 109,022 | ✓ | 432.05 | 421 | 419 | 401 | 33% | 10% | -9% | 11% | **64** |  | [094_INDUSTOWER.md](analyses_topmcap/094_INDUSTOWER.md) (fails #8) |
| 29 | ACUTAAS | Healthcare | 24,172 |  | 2951.20 | 2474 | 2024 | 1865 | 172% | 2% | 45% | 0% | **None** |  | [302_ACUTAAS.md](analyses_topmcap/302_ACUTAAS.md) (fails #8) |
| 30 | BELRISE | Automobile and Auto Co | 19,250 |  | 216.36 | 203 | 180 | 172 | 136% | 5% | 15% | 0% | **None** |  | — (fails #8) |

## F&O-tradeable Stage-2 names (39)

(Subset of the table above, intersected with NSE F&O eligibility from `top500_ranked.json`.)

| # | Ticker | RS | Sector | Lot size | Price | 12m ret |
|---:|---|---:|---|---:|---:|---:|
| 1 | **MCX** | 99 | Financial Services | 625 | 3269.90 | 153% |
| 2 | **POWERINDIA** | 99 | Capital Goods | 25 | 35555.00 | 122% |
| 3 | **NATIONALUM** | 98 | Metals & Mining | 1875 | 409.25 | 135% |
| 4 | **ADANIPOWER** | 97 | Power | 3550 | 219.32 | 95% |
| 5 | **BSE** | 97 | Financial Services | 375 | 4193.80 | 69% |
| 6 | **BHEL** | 97 | Capital Goods | 2625 | 408.55 | 68% |
| 7 | **LAURUSLABS** | 96 | Healthcare | 850 | 1343.50 | 122% |
| 8 | **ADANIENSOL** | 95 | Power | 675 | 1367.90 | 50% |
| 9 | **SAIL** | 95 | Metals & Mining | 4700 | 201.21 | 67% |
| 10 | **HINDALCO** | 94 | Metals & Mining | 700 | 1109.20 | 70% |
| 11 | **CUMMINSIND** | 92 | Capital Goods | 200 | 5353.00 | 81% |
| 12 | **ADANIGREEN** | 91 | Power | 600 | 1362.30 | 34% |
| 13 | **BHARATFORG** | 91 | Automobile and Auto Comp | 500 | 1897.70 | 51% |
| 14 | **HINDZINC** | 90 | Metals & Mining | 1225 | 632.25 | 46% |
| 15 | **POLYCAB** | 89 | Capital Goods | 125 | 9263.50 | 53% |
| 16 | **KEI** | 89 | Capital Goods | 175 | 5260.50 | 52% |
| 17 | **ANGELONE** | 88 | Financial Services | 2500 | 339.35 | 24% |
| 18 | **NAM-INDIA** | 88 | Financial Services | 625 | 1080.40 | 48% |
| 19 | **MOTHERSON** | 86 | Automobile and Auto Comp | 6150 | 136.18 | 39% |
| 20 | **AUROPHARMA** | 86 | Healthcare | 550 | 1463.50 | 22% |
| 21 | **GLENMARK** | 85 | Healthcare | 375 | 2259.10 | 57% |
| 22 | **ADANIPORTS** | 85 | Services | 475 | 1786.90 | 28% |
| 23 | **ABB** | 84 | Capital Goods | 125 | 6689.50 | 15% |
| 24 | **RBLBANK** | 82 | Financial Services | 3175 | 334.35 | 58% |
| 25 | **FEDERALBNK** | 82 | Financial Services | 2500 | 287.20 | 43% |
| 26 | **NMDC** | 82 | Metals & Mining | 6750 | 87.85 | 31% |
| 27 | **SIEMENS** | 82 | Capital Goods | 175 | 3811.70 | 24% |
| 28 | **TATASTEEL** | 81 | Metals & Mining | 2750 | 209.19 | 36% |
| 29 | **SONACOMS** | 80 | Automobile and Auto Comp | 1225 | 593.75 | 11% |
| 30 | **TORNTPHARM** | 80 | Healthcare | 125 | 4486.20 | 37% |
| 31 | **ONGC** | 80 | Oil, Gas & Consumable Fu | 2250 | 290.00 | 24% |
| 32 | **OIL** | 79 | Oil, Gas & Consumable Fu | 1400 | 499.75 | 21% |
| 33 | **NESTLEIND** | 79 | Fast Moving Consumer Goo | 500 | 1423.10 | 19% |
| 34 | **COALINDIA** | 79 | Oil, Gas & Consumable Fu | 1350 | 456.55 | 21% |
| 35 | **BAJAJ-AUTO** | 78 | Automobile and Auto Comp | 75 | 10549.50 | 22% |
| 36 | **NYKAA** | 77 | Consumer Services | 3125 | 277.25 | 41% |
| 37 | **AUBANK** | 77 | Financial Services | 1000 | 977.90 | 43% |
| 38 | **JSWSTEEL** | 75 | Metals & Mining | 675 | 1285.50 | 26% |
| 39 | **JINDALSTEL** | 74 | Metals & Mining | 625 | 1209.90 | 25% |

## Excluded (25 — insufficient price history)

`ANTHEM`, `CANHLIFE`, `CEMPRO`, `CPPLUS`, `EMMVEE`, `FINBUD`, `GROWW`, `ICICIAMC`, `JAINREC`, `JSWCEMENT`, `JSWDULUX`, `LENSKART`, `LGEINDIA`, `LTM`, `MEESHO`, `PINELABS`, `PIRAMALFIN`, `PWL`, `TATACAP`, `TENNIND`, `TMCV`, `TMPV`, `TRAVELFOOD`, `URBANCO`, `YAAP`

Most of these are 2025-26 IPOs (e.g. ANTHEM, GROWW, ICICIAMC, JSWCEMENT) that do not have 200 daily bars of history yet, plus a handful of non-NSE/internal ids.

---

## Method notes & caveats

1. **RS rank** is computed using IBD's weighted return formula `2·R₃ₘ + R₆ₘ + R₉ₘ + R₁₂ₘ`, then percentile-ranked **within this 487-stock universe** (not vs the entire NSE). A rank of 70 here means "top-30 % momentum among researched names".
2. **200-DMA slope** is positive if the 200-DMA today is higher than 21 trading days ago. The 4-month bonus column (`✓`) flags stocks where the 200-DMA has been rising for ≥ 90 trading days — Minervini's "preferred" condition.
3. Prices use **auto-adjusted close** (yfinance), so splits and dividends are handled.
4. 52-week high/low use the trailing 252 trading days.
5. The screen is **technical only** — it deliberately ignores fundamentals, doc evidence and super-investor entries that drove the original baskets. Cross-reference with the per-stock deep-dive MD (rightmost column) before acting.
6. Last bar = **2026-05-22**. Re-run `python tools/screen_minervini.py` to refresh (cache lives in `data/price_history/*.parquet`, TTL = 3 days).
