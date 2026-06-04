# Next 250 - BUY basket re-ranked with geo overlay + fresh technical levels

_Generated: 2026-05-13 00:00 (yfinance OHLCV asof same day)_  
_Universe: 54 BUY-rated stocks (geo-adjusted)._  
_Technical OK: **54/54** | Buy-now: **44** | Wait: **10** | Above 200d-SMA: **30/54** | Trending fully: **21** | Avg RSI: **52**_

> **Read order:** sort by *Adj+Geo* (still the primary conviction). The technical columns tell you _how_ to enter, not _whether_. A high-Adj name with a 'Wait' tag is still high conviction - just don't chase it; let it pull back.

## Method

- **Source:** Yahoo Finance daily OHLCV (`TICKER.NS` first, fallback `.BO`).
- **Stack:** EMA20, SMA50, SMA200, RSI(14), MACD/Signal, ATR(14), 60-day swing high / low.
- **Buy zone:** if CMP is within +/-5% of EMA20 -> `Buy CMP +/-1-2%`; if >5% above EMA20 -> `Wait` for pullback to EMA20; if below EMA20 but above SMA200 -> `Buy oversold`; if below SMA200 -> `Wait reclaim`.
- **Stop:** max of (CMP - 2xATR) and (60d swing low x 0.99); if above SMA50, clip to (SMA50 x 0.98); never tighter than 5% below CMP.
- **Target T1:** if CMP < 60d swing high x 0.97 -> swing high; else CMP + 2xATR.
- **RR:** (T1 - CMP) / (CMP - Stop).
- **Tag legend:** `A200/A50/A20` = above all three MAs; `A200/A50` = above 200d & 50d; `A200` = above 200d only; `B200` = below 200d. `MACD+` = MACD line above signal line. `OB`/`OS` = RSI overbought/oversold.

## Re-ranked basket with technical levels

| # | Ticker | Deep-dive | Sector | Adj+Geo | Alloc | CMP | Buy zone | Stop | T1 | RR | Tag |
|---:|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| 1 | `NATIONALUM` | [MD](analyses_topmcap/051_NATIONALUM.md) | Metals & Mining | 92.0 | Rs.3.39L | Rs.408 | Buy Rs.404-416 | Rs.331 | Rs.445 | 0.5 | A200/A50 / RSI 50 / MACD- / Uptrend (pullback) |
| 2 | `SOLARINDS` | [MD](analyses_topmcap/059_SOLARINDS.md) | Chemicals | 88.9 | Rs.3.05L | Rs.15,787 | Buy Rs.15629-16103 | Rs.11,880 | Rs.16,325 | 0.1 | A200/A50/A20 / RSI 60 / MACD- / Trending |
| 3 | `CGPOWER` | [MD](analyses_topmcap/055_CGPOWER.md) | Capital Goods | 88.9 | Rs.3.04L | Rs.847 | Buy Rs.839-864 | Rs.636 | Rs.887 | 0.2 | A200/A50/A20 / RSI 62 / MACD- / Trending |
| 4 | `MCX` | [MD](analyses_topmcap/053_MCX.md) | Financial Services | 88.4 | Rs.2.99L | Rs.3204 | Wait Rs.2922-3011 | Rs.2146 | Rs.3404 | 0.2 | A200/A50/A20 / RSI 75 OB / MACD+ / Trending |
| 5 | `PERSISTENT` | [MD](analyses_topmcap/052_PERSISTENT.md) | Information Techno | 88.1 | Rs.2.96L | Rs.4845 | Buy Rs.4797-4942 | Rs.4405 | Rs.5735 | 2.0 | B200 / RSI 42 / MACD+ / Below 200d - reset |
| 6 | `BSE` | [MD](analyses_topmcap/054_BSE.md) | Financial Services | 88.0 | Rs.2.95L | Rs.3889 | Wait Rs.3618-3727 | Rs.2512 | Rs.4095 | 0.1 | A200/A50/A20 / RSI 72 OB / MACD+ / Trending |
| 7 | `WAAREEENER` | [MD](analyses_topmcap/057_WAAREEENER.md) | Capital Goods | 87.6 | Rs.2.90L | Rs.3085 | Buy Rs.3054-3147 | Rs.2516 | Rs.3557 | 0.8 | B200 / RSI 41 / MACD- / Below 200d - reset |
| 8 | `NMDC` | [MD](analyses_topmcap/056_NMDC.md) | Metals & Mining | 86.9 | Rs.2.82L | Rs.91.1 | Buy Rs.90-93 | Rs.73.8 | Rs.96.1 | 0.3 | A200/A50/A20 / RSI 62 / MACD- / Trending |
| 9 | `PREMIERENE` | [MD](analyses_topmcap/060_PREMIERENE.md) | Capital Goods | 86.5 | Rs.2.78L | Rs.967 | Buy Rs.958-987 | Rs.660 | Rs.1054 | 0.3 | A200/A50 / RSI 46 / MACD- / Uptrend (pullback) |
| 10 | `POLYCAB` | [MD](analyses_topmcap/062_POLYCAB.md) | Capital Goods | 84.5 | Rs.2.55L | Rs.8888 | Wait Rs.8320-8572 | Rs.6624 | Rs.9220 | 0.1 | A200/A50/A20 / RSI 68 / MACD+ / Trending |
| 11 | `CUMMINSIND` | [MD](analyses_topmcap/064_CUMMINSIND.md) | Capital Goods | 83.0 | Rs.2.39L | Rs.5212 | Buy Rs.5160-5316 | Rs.4299 | Rs.5470 | 0.3 | A200/A50/A20 / RSI 55 / MACD- / Trending |
| 12 | `ASHOKLEY` | [MD](analyses_topmcap/066_ASHOKLEY.md) | Capital Goods | 81.8 | Rs.2.25L | Rs.153 | Wait reclaim Rs.165 | Rs.142 | Rs.214 | 5.3 | B200 / RSI 35 / MACD- / Below 200d - reset |
| 13 | `HINDZINC` | [MD](analyses_topmcap/068_HINDZINC.md) | Metals & Mining | 81.8 | Rs.2.25L | Rs.667 | Wait Rs.607-626 | Rs.479 | Rs.707 | 0.2 | A200/A50/A20 / RSI 71 OB / MACD+ / Trending |
| 14 | `LTM` | [MD](analyses_topmcap/061_LTM.md) | Information Techno | 81.7 | Rs.2.24L | Rs.4095 | Wait reclaim Rs.4333 | Rs.3812 | Rs.5696 | 5.7 | B200 / RSI 37 / MACD- / Below 200d - reset |
| 15 | `APLAPOLLO` | [MD](analyses_topmcap/074_APLAPOLLO.md) | Capital Goods | 80.2 | Rs.2.06L | Rs.1891 | Buy Rs.1872-1929 | Rs.1767 | Rs.2301 | 3.3 | A200 / RSI 41 / MACD- / LT-up, ST-weak |
| 16 | `HEROMOTOCO` | [MD](analyses_topmcap/058_HEROMOTOCO.md) | Automobile and Aut | 80.0 | Rs.2.05L | Rs.4995 | Buy Rs.4945-5095 | Rs.4662 | Rs.5840 | 2.5 | B200 / RSI 41 / MACD+ / Below 200d - reset |
| 17 | `HAL` | [MD](analyses_topmcap/086_HAL.md) | Capital Goods | 80.0 | Rs.2.04L | Rs.4618 | Buy Rs.4572-4711 | Rs.3444 | Rs.4836 | 0.2 | A200/A50/A20 / RSI 63 / MACD+ / Trending |
| 18 | `COFORGE` | [MD](analyses_topmcap/065_COFORGE.md) | Information Techno | 79.9 | Rs.2.04L | Rs.1297 | Buy Rs.1284-1323 | Rs.998 | Rs.1501 | 0.7 | B200 / RSI 55 / MACD+ / Below 200d - reset |
| 19 | `KEI` | [MD](analyses_topmcap/078_KEI.md) | Capital Goods | 79.5 | Rs.1.99L | Rs.4920 | Buy Rs.4870-5018 | Rs.3898 | Rs.5303 | 0.4 | A200/A50/A20 / RSI 54 / MACD- / Trending |
| 20 | `MAZDOCK` | [MD](analyses_topmcap/087_MAZDOCK.md) | Capital Goods | 79.4 | Rs.1.98L | Rs.2518 | Buy Rs.2493-2569 | Rs.2037 | Rs.2810 | 0.6 | B200 / RSI 46 / MACD- / Below 200d - reset |
| 21 | `CAMS` | [MD](analyses_topmcap/063_CAMS.md) | Financial Services | 79.3 | Rs.1.96L | Rs.785 | Buy Rs.777-801 | Rs.605 | Rs.845 | 0.3 | A200/A50/A20 / RSI 58 / MACD+ / Trending |
| 22 | `ANGELONE` | [MD](analyses_topmcap/082_ANGELONE.md) | Financial Services | 78.8 | Rs.1.91L | Rs.298 | Buy Rs.295-304 | Rs.207 | Rs.335 | 0.4 | A200/A50 / RSI 49 / MACD- / Uptrend (pullback) |
| 23 | `BHARATFORG` | [MD](analyses_topmcap/092_BHARATFORG.md) | Automobile and Aut | 78.3 | Rs.1.86L | Rs.1946 | Buy Rs.1926-1985 | Rs.1594 | Rs.2044 | 0.3 | A200/A50/A20 / RSI 59 / MACD+ / Trending |
| 24 | `DIXON` | [MD](analyses_topmcap/077_DIXON.md) | Consumer Durables | 77.6 | Rs.1.77L | Rs.11,124 | Buy Rs.11013-11346 | Rs.9504 | Rs.11,839 | 0.4 | B200 / RSI 53 / MACD- / Below 200d - reset |
| 25 | `NAM-INDIA` | [MD](analyses_topmcap/067_NAM-INDIA.md) | Financial Services | 77.4 | Rs.1.75L | Rs.1060 | Buy Rs.1049-1081 | Rs.788 | Rs.1118 | 0.2 | A200/A50/A20 / RSI 58 / MACD- / Trending |
| 26 | `VBL` | [MD](analyses_topmcap/080_VBL.md) | Fast Moving Consum | 77.1 | Rs.1.73L | Rs.489 | Buy Rs.484-499 | Rs.377 | Rs.535 | 0.4 | A200/A50 / RSI 53 / MACD- / Uptrend (pullback) |
| 27 | `KPITTECH` | [MD](analyses_topmcap/081_KPITTECH.md) | Information Techno | 77.0 | Rs.1.71L | Rs.711 | Buy Rs.704-725 | Rs.619 | Rs.953 | 2.6 | B200 / RSI 43 / MACD- / Below 200d - reset |
| 28 | `ZYDUSLIFE` | [MD](analyses_topmcap/075_ZYDUSLIFE.md) | Healthcare | 76.7 | Rs.1.68L | Rs.939 | Buy Rs.930-958 | Rs.827 | Rs.984 | 0.4 | B200 / RSI 56 / MACD+ / Below 200d - reset |
| 29 | `PIIND` | [MD](analyses_topmcap/089_PIIND.md) | Chemicals | 76.4 | Rs.1.64L | Rs.3051 | Buy Rs.3020-3112 | Rs.2673 | Rs.3286 | 0.6 | B200 / RSI 52 / MACD- / Below 200d - reset |
| 30 | `LLOYDSME` | [MD](analyses_topmcap/091_LLOYDSME.md) | Metals & Mining | 76.4 | Rs.1.64L | Rs.1750 | Buy Rs.1732-1785 | Rs.1109 | Rs.1846 | 0.2 | A200/A50/A20 / RSI 67 / MACD- / Trending |
| 31 | `NBCC` | [MD](analyses_topmcap/093_NBCC.md) | Construction | 76.3 | Rs.1.63L | Rs.94.9 | Buy Rs.94-97 | Rs.76.4 | Rs.102 | 0.4 | B200 / RSI 54 / MACD- / Below 200d - reset |
| 32 | `KFINTECH` | [MD](analyses_topmcap/071_KFINTECH.md) | Financial Services | 76.2 | Rs.1.62L | Rs.834 | Wait reclaim Rs.910 | Rs.769 | Rs.1061 | 3.5 | B200 / RSI 35 / MACD- / Below 200d - reset |
| 33 | `LUPIN` | [MD](analyses_topmcap/083_LUPIN.md) | Healthcare | 75.8 | Rs.1.57L | Rs.2216 | Buy Rs.2193-2260 | Rs.2088 | Rs.2494 | 2.2 | A200 / RSI 38 / MACD- / LT-up, ST-weak |
| 34 | `ADANIPOWER` | [MD](analyses_topmcap/099_ADANIPOWER.md) | Power | 75.5 | Rs.1.54L | Rs.214 | Buy Rs.212-218 | Rs.129 | Rs.234 | 0.2 | A200/A50/A20 / RSI 58 / MACD- / Trending |
| 35 | `ANANDRATHI` | [MD](analyses_topmcap/073_ANANDRATHI.md) | Financial Services | 75.3 | Rs.1.52L | Rs.3550 | Buy Rs.3515-3621 | Rs.2874 | Rs.3735 | 0.3 | A200/A50/A20 / RSI 56 / MACD- / Trending |
| 36 | `TVSMOTOR` | [MD](analyses_topmcap/079_TVSMOTOR.md) | Automobile and Aut | 75.2 | Rs.1.51L | Rs.3527 | Buy Rs.3492-3598 | Rs.3249 | Rs.3970 | 1.6 | A200 / RSI 45 / MACD+ / LT-up, ST-weak |
| 37 | `PHOENIXLTD` | [MD](analyses_topmcap/072_PHOENIXLTD.md) | Realty | 75.2 | Rs.1.50L | Rs.1738 | Buy Rs.1721-1773 | Rs.1451 | Rs.1856 | 0.4 | A200/A50 / RSI 48 / MACD- / Uptrend (pullback) |
| 38 | `INDUSTOWER` | [MD](analyses_topmcap/094_INDUSTOWER.md) | Telecommunication | 74.8 | Rs.1.47L | Rs.413 | Buy Rs.409-421 | Rs.387 | Rs.482 | 2.6 | A200 / RSI 50 / MACD+ / LT-up, ST-weak |
| 39 | `GODFRYPHLP` | [MD](analyses_topmcap/088_GODFRYPHLP.md) | Fast Moving Consum | 74.4 | Rs.1.42L | Rs.2419 | Wait Rs.2227-2295 | Rs.1814 | Rs.2635 | 0.4 | B200 / RSI 66 / MACD+ / Below 200d - reset |
| 40 | `APARINDS` | [MD](analyses_topmcap/104_APARINDS.md) | Capital Goods | 74.1 | Rs.1.39L | Rs.12,424 | Buy Rs.12300-12672 | Rs.8767 | Rs.12,998 | 0.2 | A200/A50/A20 / RSI 60 / MACD- / Trending |
| 41 | `JSL` | [MD](analyses_topmcap/101_JSL.md) | Metals & Mining | 74.1 | Rs.1.38L | Rs.725 | Buy Rs.718-740 | Rs.667 | Rs.815 | 1.6 | B200 / RSI 36 / MACD- / Below 200d - reset |
| 42 | `UNOMINDA` | [MD](analyses_topmcap/085_UNOMINDA.md) | Automobile and Aut | 74.0 | Rs.1.37L | Rs.1126 | Buy Rs.1115-1149 | Rs.984 | Rs.1255 | 0.9 | B200 / RSI 51 / MACD+ / Below 200d - reset |
| 43 | `HINDPETRO` | [MD](analyses_topmcap/069_HINDPETRO.md) | Oil, Gas & Consuma | 73.8 | Rs.1.35L | Rs.390 | Buy Rs.386-398 | Rs.313 | Rs.465 | 1.0 | B200 / RSI 56 / MACD+ / Below 200d - reset |
| 44 | `KALYANKJIL` | [MD](analyses_topmcap/076_KALYANKJIL.md) | Consumer Durables | 73.7 | Rs.1.34L | Rs.355 | Wait reclaim Rs.402 | Rs.323 | Rs.453 | 3.0 | B200 / RSI 30 OS / MACD- / Below 200d - reset |
| 45 | `BPCL` | [MD](analyses_topmcap/070_BPCL.md) | Oil, Gas & Consuma | 73.4 | Rs.1.30L | Rs.297 | Buy Rs.294-303 | Rs.264 | Rs.390 | 2.8 | B200 / RSI 45 / MACD- / Below 200d - reset |
| 46 | `BLUESTARCO` | [MD](analyses_topmcap/097_BLUESTARCO.md) | Consumer Durables | 73.3 | Rs.1.29L | Rs.1631 | Wait reclaim Rs.1749 | Rs.1436 | Rs.2030 | 2.0 | B200 / RSI 35 / MACD- / Below 200d - reset |
| 47 | `SONACOMS` | [MD](analyses_topmcap/100_SONACOMS.md) | Automobile and Aut | 72.3 | Rs.1.18L | Rs.591 | Buy Rs.585-603 | Rs.470 | Rs.614 | 0.2 | A200/A50/A20 / RSI 58 / MACD- / Trending |
| 48 | `NATCOPHARM` | [MD](analyses_topmcap/096_NATCOPHARM.md) | Healthcare | 72.3 | Rs.1.18L | Rs.1172 | Buy Rs.1160-1195 | Rs.811 | Rs.1227 | 0.2 | A200/A50/A20 / RSI 66 / MACD+ / Trending |
| 49 | `OFSS` | [MD](analyses_topmcap/098_OFSS.md) | Information Techno | 72.2 | Rs.1.17L | Rs.8928 | Buy Rs.8839-9107 | Rs.6172 | Rs.9898 | 0.4 | A200/A50/A20 / RSI 56 / MACD- / Trending |
| 50 | `OBEROIRLTY` | [MD](analyses_topmcap/084_OBEROIRLTY.md) | Realty | 71.8 | Rs.1.13L | Rs.1619 | Buy Rs.1603-1651 | Rs.1377 | Rs.1754 | 0.6 | B200 / RSI 46 / MACD- / Below 200d - reset |
| 51 | `360ONE` | [MD](analyses_topmcap/090_360ONE.md) | Financial Services | 71.4 | Rs.1.08L | Rs.1078 | Buy Rs.1067-1099 | Rs.897 | Rs.1147 | 0.4 | B200 / RSI 54 / MACD+ / Below 200d - reset |
| 52 | `TORNTPHARM` | [MD](analyses_topmcap/103_TORNTPHARM.md) | Healthcare | 70.2 | Rs.0.95L | Rs.4296 | Buy Rs.4253-4382 | Rs.3832 | Rs.4555 | 0.6 | A200/A50/A20 / RSI 53 / MACD+ / Trending |
| 53 | `LODHA` | [MD](analyses_topmcap/095_LODHA.md) | Realty | 69.6 | Rs.0.88L | Rs.874 | Buy Rs.865-891 | Rs.644 | Rs.1113 | 1.0 | B200 / RSI 48 / MACD- / Below 200d - reset |
| 54 | `LICI` | [MD](analyses_topmcap/102_LICI.md) | Financial Services | 69.3 | Rs.0.85L | Rs.787 | Buy Rs.779-803 | Rs.714 | Rs.896 | 1.5 | B200 / RSI 43 / MACD- / Below 200d - reset |

## Buy-now subset (44)

Names where price is in the entry zone right now (no need to wait for a pullback). Sort still by Adj+Geo.

| # | Ticker | Deep-dive | Adj+Geo | Alloc | CMP | Buy | Stop | T1 | RR | Risk %  | Reward % |
|---:|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | `NATIONALUM` | [MD](analyses_topmcap/051_NATIONALUM.md) | 92.0 | Rs.3.39L | Rs.408 | Buy Rs.404-416 | Rs.331 | Rs.445 | 0.5 | 18.9% | 9.0% |
| 2 | `SOLARINDS` | [MD](analyses_topmcap/059_SOLARINDS.md) | 88.9 | Rs.3.05L | Rs.15,787 | Buy Rs.15629-16103 | Rs.11,880 | Rs.16,325 | 0.1 | 24.7% | 3.4% |
| 3 | `CGPOWER` | [MD](analyses_topmcap/055_CGPOWER.md) | 88.9 | Rs.3.04L | Rs.847 | Buy Rs.839-864 | Rs.636 | Rs.887 | 0.2 | 24.9% | 4.7% |
| 4 | `PERSISTENT` | [MD](analyses_topmcap/052_PERSISTENT.md) | 88.1 | Rs.2.96L | Rs.4845 | Buy Rs.4797-4942 | Rs.4405 | Rs.5735 | 2.0 | 9.1% | 18.4% |
| 5 | `WAAREEENER` | [MD](analyses_topmcap/057_WAAREEENER.md) | 87.6 | Rs.2.90L | Rs.3085 | Buy Rs.3054-3147 | Rs.2516 | Rs.3557 | 0.8 | 18.5% | 15.3% |
| 6 | `NMDC` | [MD](analyses_topmcap/056_NMDC.md) | 86.9 | Rs.2.82L | Rs.91.1 | Buy Rs.90-93 | Rs.73.8 | Rs.96.1 | 0.3 | 19.0% | 5.4% |
| 7 | `PREMIERENE` | [MD](analyses_topmcap/060_PREMIERENE.md) | 86.5 | Rs.2.78L | Rs.967 | Buy Rs.958-987 | Rs.660 | Rs.1054 | 0.3 | 31.8% | 9.0% |
| 8 | `CUMMINSIND` | [MD](analyses_topmcap/064_CUMMINSIND.md) | 83.0 | Rs.2.39L | Rs.5212 | Buy Rs.5160-5316 | Rs.4299 | Rs.5470 | 0.3 | 17.5% | 5.0% |
| 9 | `APLAPOLLO` | [MD](analyses_topmcap/074_APLAPOLLO.md) | 80.2 | Rs.2.06L | Rs.1891 | Buy Rs.1872-1929 | Rs.1767 | Rs.2301 | 3.3 | 6.6% | 21.7% |
| 10 | `HEROMOTOCO` | [MD](analyses_topmcap/058_HEROMOTOCO.md) | 80.0 | Rs.2.05L | Rs.4995 | Buy Rs.4945-5095 | Rs.4662 | Rs.5840 | 2.5 | 6.7% | 16.9% |
| 11 | `HAL` | [MD](analyses_topmcap/086_HAL.md) | 80.0 | Rs.2.04L | Rs.4618 | Buy Rs.4572-4711 | Rs.3444 | Rs.4836 | 0.2 | 25.4% | 4.7% |
| 12 | `COFORGE` | [MD](analyses_topmcap/065_COFORGE.md) | 79.9 | Rs.2.04L | Rs.1297 | Buy Rs.1284-1323 | Rs.998 | Rs.1501 | 0.7 | 23.1% | 15.7% |
| 13 | `KEI` | [MD](analyses_topmcap/078_KEI.md) | 79.5 | Rs.1.99L | Rs.4920 | Buy Rs.4870-5018 | Rs.3898 | Rs.5303 | 0.4 | 20.8% | 7.8% |
| 14 | `MAZDOCK` | [MD](analyses_topmcap/087_MAZDOCK.md) | 79.4 | Rs.1.98L | Rs.2518 | Buy Rs.2493-2569 | Rs.2037 | Rs.2810 | 0.6 | 19.1% | 11.6% |
| 15 | `CAMS` | [MD](analyses_topmcap/063_CAMS.md) | 79.3 | Rs.1.96L | Rs.785 | Buy Rs.777-801 | Rs.605 | Rs.845 | 0.3 | 22.9% | 7.6% |
| 16 | `ANGELONE` | [MD](analyses_topmcap/082_ANGELONE.md) | 78.8 | Rs.1.91L | Rs.298 | Buy Rs.295-304 | Rs.207 | Rs.335 | 0.4 | 30.7% | 12.3% |
| 17 | `BHARATFORG` | [MD](analyses_topmcap/092_BHARATFORG.md) | 78.3 | Rs.1.86L | Rs.1946 | Buy Rs.1926-1985 | Rs.1594 | Rs.2044 | 0.3 | 18.1% | 5.0% |
| 18 | `DIXON` | [MD](analyses_topmcap/077_DIXON.md) | 77.6 | Rs.1.77L | Rs.11,124 | Buy Rs.11013-11346 | Rs.9504 | Rs.11,839 | 0.4 | 14.6% | 6.4% |
| 19 | `NAM-INDIA` | [MD](analyses_topmcap/067_NAM-INDIA.md) | 77.4 | Rs.1.75L | Rs.1060 | Buy Rs.1049-1081 | Rs.788 | Rs.1118 | 0.2 | 25.6% | 5.5% |
| 20 | `VBL` | [MD](analyses_topmcap/080_VBL.md) | 77.1 | Rs.1.73L | Rs.489 | Buy Rs.484-499 | Rs.377 | Rs.535 | 0.4 | 22.9% | 9.3% |
| 21 | `KPITTECH` | [MD](analyses_topmcap/081_KPITTECH.md) | 77.0 | Rs.1.71L | Rs.711 | Buy Rs.704-725 | Rs.619 | Rs.953 | 2.6 | 12.9% | 34.1% |
| 22 | `ZYDUSLIFE` | [MD](analyses_topmcap/075_ZYDUSLIFE.md) | 76.7 | Rs.1.68L | Rs.939 | Buy Rs.930-958 | Rs.827 | Rs.984 | 0.4 | 11.9% | 4.8% |
| 23 | `PIIND` | [MD](analyses_topmcap/089_PIIND.md) | 76.4 | Rs.1.64L | Rs.3051 | Buy Rs.3020-3112 | Rs.2673 | Rs.3286 | 0.6 | 12.4% | 7.7% |
| 24 | `LLOYDSME` | [MD](analyses_topmcap/091_LLOYDSME.md) | 76.4 | Rs.1.64L | Rs.1750 | Buy Rs.1732-1785 | Rs.1109 | Rs.1846 | 0.2 | 36.6% | 5.5% |
| 25 | `NBCC` | [MD](analyses_topmcap/093_NBCC.md) | 76.3 | Rs.1.63L | Rs.94.9 | Buy Rs.94-97 | Rs.76.4 | Rs.102 | 0.4 | 19.5% | 7.5% |
| 26 | `LUPIN` | [MD](analyses_topmcap/083_LUPIN.md) | 75.8 | Rs.1.57L | Rs.2216 | Buy Rs.2193-2260 | Rs.2088 | Rs.2494 | 2.2 | 5.8% | 12.6% |
| 27 | `ADANIPOWER` | [MD](analyses_topmcap/099_ADANIPOWER.md) | 75.5 | Rs.1.54L | Rs.214 | Buy Rs.212-218 | Rs.129 | Rs.234 | 0.2 | 39.5% | 9.6% |
| 28 | `ANANDRATHI` | [MD](analyses_topmcap/073_ANANDRATHI.md) | 75.3 | Rs.1.52L | Rs.3550 | Buy Rs.3515-3621 | Rs.2874 | Rs.3735 | 0.3 | 19.0% | 5.2% |
| 29 | `TVSMOTOR` | [MD](analyses_topmcap/079_TVSMOTOR.md) | 75.2 | Rs.1.51L | Rs.3527 | Buy Rs.3492-3598 | Rs.3249 | Rs.3970 | 1.6 | 7.9% | 12.6% |
| 30 | `PHOENIXLTD` | [MD](analyses_topmcap/072_PHOENIXLTD.md) | 75.2 | Rs.1.50L | Rs.1738 | Buy Rs.1721-1773 | Rs.1451 | Rs.1856 | 0.4 | 16.5% | 6.8% |
| 31 | `INDUSTOWER` | [MD](analyses_topmcap/094_INDUSTOWER.md) | 74.8 | Rs.1.47L | Rs.413 | Buy Rs.409-421 | Rs.387 | Rs.482 | 2.6 | 6.4% | 16.5% |
| 32 | `APARINDS` | [MD](analyses_topmcap/104_APARINDS.md) | 74.1 | Rs.1.39L | Rs.12,424 | Buy Rs.12300-12672 | Rs.8767 | Rs.12,998 | 0.2 | 29.4% | 4.6% |
| 33 | `JSL` | [MD](analyses_topmcap/101_JSL.md) | 74.1 | Rs.1.38L | Rs.725 | Buy Rs.718-740 | Rs.667 | Rs.815 | 1.6 | 8.0% | 12.4% |
| 34 | `UNOMINDA` | [MD](analyses_topmcap/085_UNOMINDA.md) | 74.0 | Rs.1.37L | Rs.1126 | Buy Rs.1115-1149 | Rs.984 | Rs.1255 | 0.9 | 12.6% | 11.4% |
| 35 | `HINDPETRO` | [MD](analyses_topmcap/069_HINDPETRO.md) | 73.8 | Rs.1.35L | Rs.390 | Buy Rs.386-398 | Rs.313 | Rs.465 | 1.0 | 19.8% | 19.1% |
| 36 | `BPCL` | [MD](analyses_topmcap/070_BPCL.md) | 73.4 | Rs.1.30L | Rs.297 | Buy Rs.294-303 | Rs.264 | Rs.390 | 2.8 | 11.2% | 31.2% |
| 37 | `SONACOMS` | [MD](analyses_topmcap/100_SONACOMS.md) | 72.3 | Rs.1.18L | Rs.591 | Buy Rs.585-603 | Rs.470 | Rs.614 | 0.2 | 20.6% | 3.8% |
| 38 | `NATCOPHARM` | [MD](analyses_topmcap/096_NATCOPHARM.md) | 72.3 | Rs.1.18L | Rs.1172 | Buy Rs.1160-1195 | Rs.811 | Rs.1227 | 0.2 | 30.8% | 4.7% |
| 39 | `OFSS` | [MD](analyses_topmcap/098_OFSS.md) | 72.2 | Rs.1.17L | Rs.8928 | Buy Rs.8839-9107 | Rs.6172 | Rs.9898 | 0.4 | 30.9% | 10.9% |
| 40 | `OBEROIRLTY` | [MD](analyses_topmcap/084_OBEROIRLTY.md) | 71.8 | Rs.1.13L | Rs.1619 | Buy Rs.1603-1651 | Rs.1377 | Rs.1754 | 0.6 | 14.9% | 8.4% |
| 41 | `360ONE` | [MD](analyses_topmcap/090_360ONE.md) | 71.4 | Rs.1.08L | Rs.1078 | Buy Rs.1067-1099 | Rs.897 | Rs.1147 | 0.4 | 16.8% | 6.4% |
| 42 | `TORNTPHARM` | [MD](analyses_topmcap/103_TORNTPHARM.md) | 70.2 | Rs.0.95L | Rs.4296 | Buy Rs.4253-4382 | Rs.3832 | Rs.4555 | 0.6 | 10.8% | 6.0% |
| 43 | `LODHA` | [MD](analyses_topmcap/095_LODHA.md) | 69.6 | Rs.0.88L | Rs.874 | Buy Rs.865-891 | Rs.644 | Rs.1113 | 1.0 | 26.3% | 27.4% |
| 44 | `LICI` | [MD](analyses_topmcap/102_LICI.md) | 69.3 | Rs.0.85L | Rs.787 | Buy Rs.779-803 | Rs.714 | Rs.896 | 1.5 | 9.2% | 13.9% |

## Wait-for-pullback subset (10)

Names where price is extended above EMA20 (>5%) - keep a buy-stop alert at the listed zone instead of chasing.

| # | Ticker | Deep-dive | Adj+Geo | Alloc | CMP | %ext above EMA20 | Wait zone | Stop (if filled) | T1 |
|---:|---|---|---:|---:|---:|---:|---|---:|---:|
| 1 | `MCX` | [MD](analyses_topmcap/053_MCX.md) | 88.4 | Rs.2.99L | Rs.3204 | +8.6% | Wait Rs.2922-3011 | Rs.2146 | Rs.3404 |
| 2 | `BSE` | [MD](analyses_topmcap/054_BSE.md) | 88.0 | Rs.2.95L | Rs.3889 | +6.4% | Wait Rs.3618-3727 | Rs.2512 | Rs.4095 |
| 3 | `POLYCAB` | [MD](analyses_topmcap/062_POLYCAB.md) | 84.5 | Rs.2.55L | Rs.8888 | +5.8% | Wait Rs.8320-8572 | Rs.6624 | Rs.9220 |
| 4 | `ASHOKLEY` | [MD](analyses_topmcap/066_ASHOKLEY.md) | 81.8 | Rs.2.25L | Rs.153 | -7.3% | Wait reclaim Rs.165 | Rs.142 | Rs.214 |
| 5 | `HINDZINC` | [MD](analyses_topmcap/068_HINDZINC.md) | 81.8 | Rs.2.25L | Rs.667 | +8.8% | Wait Rs.607-626 | Rs.479 | Rs.707 |
| 6 | `LTM` | [MD](analyses_topmcap/061_LTM.md) | 81.7 | Rs.2.24L | Rs.4095 | -5.5% | Wait reclaim Rs.4333 | Rs.3812 | Rs.5696 |
| 7 | `KFINTECH` | [MD](analyses_topmcap/071_KFINTECH.md) | 76.2 | Rs.1.62L | Rs.834 | -8.3% | Wait reclaim Rs.910 | Rs.769 | Rs.1061 |
| 8 | `GODFRYPHLP` | [MD](analyses_topmcap/088_GODFRYPHLP.md) | 74.4 | Rs.1.42L | Rs.2419 | +7.5% | Wait Rs.2227-2295 | Rs.1814 | Rs.2635 |
| 9 | `KALYANKJIL` | [MD](analyses_topmcap/076_KALYANKJIL.md) | 73.7 | Rs.1.34L | Rs.355 | -11.6% | Wait reclaim Rs.402 | Rs.323 | Rs.453 |
| 10 | `BLUESTARCO` | [MD](analyses_topmcap/097_BLUESTARCO.md) | 73.3 | Rs.1.29L | Rs.1631 | -6.8% | Wait reclaim Rs.1749 | Rs.1436 | Rs.2030 |

## Caution: trading **below 200d-SMA** (24)

These have BUY fundamentals + geo support but the long-term trend has broken. Wait for a clean reclaim of SMA200 before sizing in.

| Ticker | Deep-dive | Sector | Adj+Geo | CMP | SMA200 | %below | Reclaim trigger |
|---|---|---|---:|---:|---:|---:|---|
| `PERSISTENT` | [MD](analyses_topmcap/052_PERSISTENT.md) | Information Techno | 88.1 | Rs.4845 | Rs.5555 | -12.8% | Daily close above Rs.5555 for 3 sessions |
| `WAAREEENER` | [MD](analyses_topmcap/057_WAAREEENER.md) | Capital Goods | 87.6 | Rs.3085 | Rs.3126 | -1.3% | Daily close above Rs.3126 for 3 sessions |
| `ASHOKLEY` | [MD](analyses_topmcap/066_ASHOKLEY.md) | Capital Goods | 81.8 | Rs.153 | Rs.160 | -4.4% | Daily close above Rs.160 for 3 sessions |
| `LTM` | [MD](analyses_topmcap/061_LTM.md) | Information Techno | 81.7 | Rs.4095 | Rs.5281 | -22.5% | Daily close above Rs.5281 for 3 sessions |
| `HEROMOTOCO` | [MD](analyses_topmcap/058_HEROMOTOCO.md) | Automobile and Aut | 80.0 | Rs.4995 | Rs.5420 | -7.8% | Daily close above Rs.5420 for 3 sessions |
| `COFORGE` | [MD](analyses_topmcap/065_COFORGE.md) | Information Techno | 79.9 | Rs.1297 | Rs.1580 | -17.9% | Daily close above Rs.1580 for 3 sessions |
| `MAZDOCK` | [MD](analyses_topmcap/087_MAZDOCK.md) | Capital Goods | 79.4 | Rs.2518 | Rs.2602 | -3.2% | Daily close above Rs.2602 for 3 sessions |
| `DIXON` | [MD](analyses_topmcap/077_DIXON.md) | Consumer Durables | 77.6 | Rs.11,124 | Rs.13,649 | -18.5% | Daily close above Rs.13,649 for 3 sessions |
| `KPITTECH` | [MD](analyses_topmcap/081_KPITTECH.md) | Information Techno | 77.0 | Rs.711 | Rs.1049 | -32.3% | Daily close above Rs.1049 for 3 sessions |
| `ZYDUSLIFE` | [MD](analyses_topmcap/075_ZYDUSLIFE.md) | Healthcare | 76.7 | Rs.939 | Rs.942 | -0.3% | Daily close above Rs.942 for 3 sessions |
| `PIIND` | [MD](analyses_topmcap/089_PIIND.md) | Chemicals | 76.4 | Rs.3051 | Rs.3381 | -9.8% | Daily close above Rs.3381 for 3 sessions |
| `NBCC` | [MD](analyses_topmcap/093_NBCC.md) | Construction | 76.3 | Rs.94.9 | Rs.104 | -8.5% | Daily close above Rs.104 for 3 sessions |
| `KFINTECH` | [MD](analyses_topmcap/071_KFINTECH.md) | Financial Services | 76.2 | Rs.834 | Rs.1039 | -19.7% | Daily close above Rs.1039 for 3 sessions |
| `GODFRYPHLP` | [MD](analyses_topmcap/088_GODFRYPHLP.md) | Fast Moving Consum | 74.4 | Rs.2419 | Rs.2703 | -10.5% | Daily close above Rs.2703 for 3 sessions |
| `JSL` | [MD](analyses_topmcap/101_JSL.md) | Metals & Mining | 74.1 | Rs.725 | Rs.764 | -5.1% | Daily close above Rs.764 for 3 sessions |
| `UNOMINDA` | [MD](analyses_topmcap/085_UNOMINDA.md) | Automobile and Aut | 74.0 | Rs.1126 | Rs.1200 | -6.1% | Daily close above Rs.1200 for 3 sessions |
| `HINDPETRO` | [MD](analyses_topmcap/069_HINDPETRO.md) | Oil, Gas & Consuma | 73.8 | Rs.390 | Rs.424 | -7.9% | Daily close above Rs.424 for 3 sessions |
| `KALYANKJIL` | [MD](analyses_topmcap/076_KALYANKJIL.md) | Consumer Durables | 73.7 | Rs.355 | Rs.467 | -23.9% | Daily close above Rs.467 for 3 sessions |
| `BPCL` | [MD](analyses_topmcap/070_BPCL.md) | Oil, Gas & Consuma | 73.4 | Rs.297 | Rs.339 | -12.4% | Daily close above Rs.339 for 3 sessions |
| `BLUESTARCO` | [MD](analyses_topmcap/097_BLUESTARCO.md) | Consumer Durables | 73.3 | Rs.1631 | Rs.1829 | -10.8% | Daily close above Rs.1829 for 3 sessions |
| `OBEROIRLTY` | [MD](analyses_topmcap/084_OBEROIRLTY.md) | Realty | 71.8 | Rs.1619 | Rs.1624 | -0.3% | Daily close above Rs.1624 for 3 sessions |
| `360ONE` | [MD](analyses_topmcap/090_360ONE.md) | Financial Services | 71.4 | Rs.1078 | Rs.1093 | -1.4% | Daily close above Rs.1093 for 3 sessions |
| `LODHA` | [MD](analyses_topmcap/095_LODHA.md) | Realty | 69.6 | Rs.874 | Rs.1071 | -18.4% | Daily close above Rs.1071 for 3 sessions |
| `LICI` | [MD](analyses_topmcap/102_LICI.md) | Financial Services | 69.3 | Rs.787 | Rs.857 | -8.2% | Daily close above Rs.857 for 3 sessions |

## Top 10 by Risk:Reward (T1 distance / Stop distance)

| Ticker | Deep-dive | Adj+Geo | CMP | Stop | T1 | RR | Risk % | Reward % |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `LTM` | [MD](analyses_topmcap/061_LTM.md) | 81.7 | Rs.4095 | Rs.3812 | Rs.5696 | 5.7 | 6.9% | 39.1% |
| `ASHOKLEY` | [MD](analyses_topmcap/066_ASHOKLEY.md) | 81.8 | Rs.153 | Rs.142 | Rs.214 | 5.3 | 7.6% | 39.7% |
| `KFINTECH` | [MD](analyses_topmcap/071_KFINTECH.md) | 76.2 | Rs.834 | Rs.769 | Rs.1061 | 3.5 | 7.8% | 27.2% |
| `APLAPOLLO` | [MD](analyses_topmcap/074_APLAPOLLO.md) | 80.2 | Rs.1891 | Rs.1767 | Rs.2301 | 3.3 | 6.6% | 21.7% |
| `KALYANKJIL` | [MD](analyses_topmcap/076_KALYANKJIL.md) | 73.7 | Rs.355 | Rs.323 | Rs.453 | 3.0 | 9.0% | 27.3% |
| `BPCL` | [MD](analyses_topmcap/070_BPCL.md) | 73.4 | Rs.297 | Rs.264 | Rs.390 | 2.8 | 11.2% | 31.2% |
| `KPITTECH` | [MD](analyses_topmcap/081_KPITTECH.md) | 77.0 | Rs.711 | Rs.619 | Rs.953 | 2.6 | 12.9% | 34.1% |
| `INDUSTOWER` | [MD](analyses_topmcap/094_INDUSTOWER.md) | 74.8 | Rs.413 | Rs.387 | Rs.482 | 2.6 | 6.4% | 16.5% |
| `HEROMOTOCO` | [MD](analyses_topmcap/058_HEROMOTOCO.md) | 80.0 | Rs.4995 | Rs.4662 | Rs.5840 | 2.5 | 6.7% | 16.9% |
| `LUPIN` | [MD](analyses_topmcap/083_LUPIN.md) | 75.8 | Rs.2216 | Rs.2088 | Rs.2494 | 2.2 | 5.8% | 12.6% |

## Notes

- This is research, **not** financial advice.
- Levels are derived from the **last close** on Yahoo Finance and recompute every day - re-run this tool before placing an order if the close has moved >2-3%.
- The *Stop* is a **technical invalidation level**, not a personal risk-budget. Position-size so that (CMP - Stop) x quantity <= 1% of total capital.
- For F&O entries: lot value already in the geo basket (`contract_value_inr`). Use cash-equivalent quantity (lot size x lots) when applying the stop.
- This overlay does not replace the per-stock thesis files in `analyses_topmcap/` - those remain the fundamental ground truth.