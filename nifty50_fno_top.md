# Nifty50 - F&O Top 15 Final Basket

_Generated: 2026-05-13 20:43_  
_Universe: 50 Nifty50 stocks (50 F&O eligible)._  
_Capital base: Rs.100 Lakh (Rs.1.00 Cr)._

## How this list was built

1. **Step A**: built the Nifty50 universe from NSE archives.
2. **Step A.5**: enriched every stock with its F&O lot size and estimated 1-lot contract value/margin (from NSE F&O master CSV).
3. **Step B**: composite-scored every stock on 8 pillars (Growth, Quality, Valuation, Balance sheet, Institutional, Promoter, Momentum, F&O tradeability) - 100-pt scale.
4. **Step C.5**: pre-fetched concalls + investor presentations + quarterly result PDFs (115 documents) so subagents could read them locally.
5. **Step D**: 4 parallel subagents wrote a 14-section deep-dive analysis for each stock (network-locked, ~10 min wall clock).
6. **Step E**: applied doc-adjusted score - **BUY +5, HOLD 0, SELL -10** based on each subagent's FINAL TRANSACTION PROPOSAL.
7. **Step G** (this file): top 15 F&O-eligible by adjusted score, with allocation, lot count, and per-stock margin requirement.

## Allocation table - the futures trader's working document

| # | Ticker | Name | Sector | Mcap (Cr) | Base | D | Adj | Call | Alloc | Lot | Cv | Margin/lot | # Lots | Margin used | Link |
|---:|---|---|---|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `COALINDIA` | Coal India Ltd. | Oil, Gas & Consumabl | 284,995 | 80.5 | +5 | 85.5 | BUY[B] | Rs.11.74L | 1350 | Rs.6.24L | Rs.1.25L | 9 | Rs.11.23L | [md](analyses_topmcap\01_COALINDIA.md) |
| 2 | `TITAN` | Titan Company Ltd. | Consumer Durables | 362,749 | 78.1 | +5 | 83.1 | BUY[B] | Rs.10.28L | 175 | Rs.7.15L | Rs.1.43L | 7 | Rs.10.01L | [md](analyses_topmcap\02_TITAN.md) |
| 3 | `EICHERMOT` | Eicher Motors Ltd. | Automobile and Auto  | 191,276 | 76.8 | +5 | 81.8 | BUY[B] | Rs.9.47L | 100 | Rs.6.97L | Rs.1.39L | 6 | Rs.8.37L | [md](analyses_topmcap\03_EICHERMOT.md) |
| 4 | `BEL` | Bharat Electronics Ltd. | Capital Goods | 312,966 | 76.4 | +5 | 81.4 | BUY[B] | Rs.9.24L | 1425 | Rs.6.10L | Rs.1.22L | 7 | Rs.8.54L | [md](analyses_topmcap\04_BEL.md) |
| 5 | `TRENT` | Trent Ltd. | Consumer Services | 145,150 | 75.7 | +5 | 80.7 | BUY[B] | Rs.8.84L | 100 | Rs.4.08L | Rs.0.82L | 10 | Rs.8.17L | [md](analyses_topmcap\05_TRENT.md) |
| 6 | `BAJAJ-AUTO` | Bajaj Auto Ltd. | Automobile and Auto  | 287,198 | 73.4 | +5 | 78.4 | BUY[B] | Rs.7.41L | 75 | Rs.7.70L | Rs.1.54L | 4 | Rs.6.16L | [md](analyses_topmcap\06_BAJAJ-AUTO.md) |
| 7 | `M&M` | Mahindra & Mahindra Ltd. | Automobile and Auto  | 386,913 | 72.8 | +5 | 77.8 | BUY[B] | Rs.7.03L | 200 | Rs.6.22L | Rs.1.24L | 5 | Rs.6.22L | [md](analyses_topmcap\07_M&M.md) |
| 8 | `BHARTIARTL` | Bharti Airtel Ltd. | Telecommunication | 1,090,240 | 72.1 | +5 | 77.1 | BUY[B] | Rs.6.59L | 475 | Rs.8.50L | Rs.1.70L | 3 | Rs.5.10L | [md](analyses_topmcap\08_BHARTIARTL.md) |
| 9 | `ADANIPORTS` | Adani Ports and Special E | Services | 400,192 | 69.5 | +5 | 74.5 | BUY[B] | Rs.5.04L | 475 | Rs.8.26L | Rs.1.65L | 3 | Rs.4.95L | [md](analyses_topmcap\09_ADANIPORTS.md) |
| 10 | `INFY` | Infosys Ltd. | Information Technolo | 455,427 | 69.5 | +5 | 74.5 | BUY[B] | Rs.5.02L | 400 | Rs.4.49L | Rs.0.90L | 5 | Rs.4.49L | [md](analyses_topmcap\10_INFY.md) |
| 11 | `MARUTI` | Maruti Suzuki India Ltd. | Automobile and Auto  | 411,954 | 69.0 | +5 | 74.0 | BUY[B] | Rs.4.70L | 50 | Rs.6.55L | Rs.1.31L | 3 | Rs.3.93L | [md](analyses_topmcap\11_MARUTI.md) |
| 12 | `HINDALCO` | Hindalco Industries Ltd. | Metals & Mining | 241,080 | 68.0 | +5 | 73.0 | BUY[B] | Rs.4.11L | 700 | Rs.7.51L | Rs.1.50L | 2 | Rs.3.00L | [md](analyses_topmcap\12_HINDALCO.md) |
| 13 | `MAXHEALTH` | Max Healthcare Institute  | Healthcare | 98,765 | 67.6 | +5 | 72.6 | BUY[B] | Rs.3.86L | 525 | Rs.5.33L | Rs.1.07L | 3 | Rs.3.20L | [md](analyses_topmcap\13_MAXHEALTH.md) |
| 14 | `SUNPHARMA` | Sun Pharmaceutical Indust | Healthcare | 437,783 | 67.4 | +5 | 72.4 | BUY[B] | Rs.3.74L | 350 | Rs.6.39L | Rs.1.28L | 2 | Rs.2.56L | [md](analyses_topmcap\14_SUNPHARMA.md) |
| 15 | `SHRIRAMFIN` | Shriram Finance Ltd. | Financial Services | 238,609 | 66.1 | +5 | 71.1 | BUY[B] | Rs.2.93L | 825 | Rs.8.37L | Rs.1.67L | 1 | Rs.1.67L | [md](analyses_topmcap\15_SHRIRAMFIN.md) |

**Summary:**  
- Total allocation deployed: Rs.100.00L of Rs.100.00L  
- Total estimated initial margin if executed at 1 lot per allocation: Rs.87.60L  
- Executable positions (>= 1 lot affordable): 15/15  
- Names where 1 lot already exceeds the basket allocation: see '(1 lot > alloc!)' flags above

## Reading the columns

- **Base**: composite score (0-100) from 8-pillar quick scoring (Step B)
- **D**: doc-evidence delta (+5 BUY, 0 HOLD, -10 SELL) from the subagent's final call
- **Adj**: Base + D - the score this list is sorted by
- **Call**: BUY (>=65), HOLD (50-65), AVOID (<50)
- **Alloc**: rupee allocation from the basket (formula: 3 + 9*norm, clipped [3,12], renormalised to 100)
- **Lot**: NSE futures lot size for current expiry
- **Cv**: 1-lot contract value at last screener close
- **Margin/lot**: estimated initial margin (~20% of contract, SPAN+Exposure rule of thumb)
- **# Lots**: floor(Alloc / Margin/lot) - how many lots the basket allocation supports
- **Margin used**: # Lots * Margin/lot - actual capital tied up if executed

## Movers (doc-adjusted re-ranking)

| Direction | Ticker | Base -> Adj | Reason |
|---|---|---|---|
| UP | `COALINDIA` | 80.5 -> 85.5 | Subagent verdict: BUY after reading docs |
| UP | `TITAN` | 78.1 -> 83.1 | Subagent verdict: BUY after reading docs |
| UP | `EICHERMOT` | 76.8 -> 81.8 | Subagent verdict: BUY after reading docs |
| UP | `BEL` | 76.4 -> 81.4 | Subagent verdict: BUY after reading docs |
| UP | `TRENT` | 75.7 -> 80.7 | Subagent verdict: BUY after reading docs |
| DOWN | `WIPRO` | 49.6 -> 39.6 | Subagent verdict: SELL after reading docs |
| DOWN | `CIPLA` | 49.5 -> 39.5 | Subagent verdict: SELL after reading docs |
| DOWN | `TATACONSUM` | 48.4 -> 38.4 | Subagent verdict: SELL after reading docs |
| DOWN | `GRASIM` | 47.2 -> 37.2 | Subagent verdict: SELL after reading docs |
| DOWN | `ADANIENT` | 43.2 -> 33.2 | Subagent verdict: SELL after reading docs |

## Notes

- This is research, **not** financial advice.
- All Nifty50 stocks are F&O-eligible by index inclusion criteria.
- Live futures basis / open interest / IV were not available in the local cache (NSE quote-derivative API requires a session bootstrap that is deferred to Step E enrichment in production runs). The lot size and contract value here are accurate as of the F&O master CSV download date.