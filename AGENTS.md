# AGENTS.md - Instructions for AI coding/research agents in this repo

This file is automatically read by GitHub Copilot CLI, Claude Code, and similar
agentic tools when a session is opened in this repository. It tells you (the
agent) how to run TradingAgents **without** any LLM provider API key.

## What this repo is

`TradingAgents` is a multi-agent (LangGraph) financial trading framework that
normally requires an OpenAI/Anthropic/Gemini/etc API key. A `copilot` mode has
been added that lets the **chat agent itself** (you) play every internal role
(4 analysts, bull + bear researcher, research manager, trader, 3-member risk
team, portfolio manager) using local data fetched via yfinance.

## When the user asks for trading research

If the user asks anything like:

- "Analyze TICKER for DATE"
- "What does TradingAgents say about TICKER?"
- "Run the agents on TICKER"
- "Should I buy/sell TICKER?"
- "Do a fresh analysis on TICKER"

...follow this exact procedure:

### Step 1 - prepare the research bundle

Run, from the repo root:

```bash
python -m copilot_runner.prepare_research --ticker <TICKER> --date <YYYY-MM-DD>
```

Notes on the ticker argument:

- For US stocks, use the bare symbol: `NVDA`, `AAPL`, `TSLA`.
- For Indian NSE listings, use the `.NS` suffix: `INFY.NS`, `TCS.NS`.
- For Indian BSE listings, use the `.BO` suffix: `INFY.BO`.
- For other exchanges, use the yfinance suffix (`.L`, `.HK`, `.T`, `.TO`, etc).
- If the user gives a bare Indian ticker (e.g. `DSSL`), pass `--ticker DSSL.NS --fallback DSSL.BO`. The collector tries both and picks whichever has a clean recent bar.
- If the user does not specify a date, use today's date in YYYY-MM-DD format.

This produces a folder `copilot_runner/out/<TICKER>_<DATE>/` containing:

- `data_pack.md`   - human-readable price + fundamentals + indicators + news
- `data_pack.json` - same data, machine-readable
- `manifest.json`  - symbol/date resolution metadata
- `runbook.md`     - your full role-by-role instructions, inlined
- `ANALYSIS.md`    - empty template for you to fill in

### Step 2 - read the bundle

Read all four files in this order:

1. `manifest.json` (so you know the actual symbol and bar date used).
2. `data_pack.md` (your single source of truth for facts).
3. `runbook.md` (your role-by-role prompts).
4. `ANALYSIS.md` (the template you must fill in).

### Step 3 - play every role

For each section in `ANALYSIS.md`, write the corresponding agent's report
following the **Required output structure** in the matching `runbook.md`
section verbatim. Tick the matching checkbox in the Completion Checklist
as you finish each section.

You are playing **every** role in the framework:

| # | Role | What it produces |
|---|---|---|
| 1 | Market Analyst (Technical) | Trend / momentum / volatility / volume read |
| 2 | Sentiment Analyst | News-proxy sentiment (acknowledge no real social data) |
| 3 | News Analyst | Catalyst read (acknowledge if news feed empty) |
| 4 | Fundamentals Analyst | Quality + valuation scorecard |
| 5 | Bull Researcher | Strongest honest case for going long |
| 6 | Bear Researcher | Strongest honest case for avoiding / shorting |
| 7 | Research Manager | Synthesis + Buy/Overweight/Hold/Underweight/Sell |
| 8 | Trader | Concrete proposal + entry/stop/sizing |
| 9 | Risk team (aggressive + conservative + neutral) | 3-way debate |
| 10 | Portfolio Manager | FINAL DECISION + thesis + 5+ cited facts |

### Step 4 - validate

After you finish, run:

```bash
python -m copilot_runner.validate_analysis --dir copilot_runner/out/<TICKER>_<DATE>
```

Fix any reported errors (missing sections, unticked checkboxes, missing
`FINAL TRANSACTION PROPOSAL` line, invalid rating value, etc.) until it
passes.

### Step 5 - report to the user

Summarise concisely: the final rating, the 2-3 most important supporting
facts, the key risk, and the path to the full `ANALYSIS.md` so they can read
the detailed multi-agent report.

## When the user asks for a top-N-by-market-cap basket scan

If the user asks anything like:

- "Top 250 stocks by market cap" / "Top 100 by mcap" / "Top N by mcap"
- "Scan the whole large-cap universe" / "Run analysis across top market-cap stocks"
- "Build a basket from top market-cap stocks" / "Rank the top N by quality"
- "Run the agents on the top 250 NSE stocks"

...follow this exact procedure. The defaults assume **Indian (NSE) market**
unless the user specifies otherwise. Default `N = 250` if not specified.

This is a **wide-and-deep, massively parallel workflow**: every stock in
the universe gets a full deep-dive analysis, and the deep-dive phase fans
out across many parallel subagents to compress wall-clock from days to
hours. Compute is not the limit — completeness is. The pattern is:

```
universe (N)  →  enrich with F&O + lot data  →  quick-score (N)
       ↓
PRE-FETCH all docs + concalls (orchestrator, strict rate-limit, fully cached)
       ↓
deep-dive ALL N — DISPATCH IN PARALLEL via 10-20 subagents
                  (each subagent reads ONLY from local cache, no network)
       ↓
re-rank with docs (all N)  →  re-rank with entry timing (all N)
       ↓
TWO master outputs:
  • topmcap_fno_top.md   — best F&O-tradeable names (futures lots, margin, basis)
  • topmcap_cash_top.md  — best cash-only names (delivery)
```

**Critical architectural rule:** ALL network I/O happens in the
orchestrator (Steps A, A.5, C.5) where it can be strictly rate-limited.
By the time the deep-dive subagents start (Step D), the local cache is
fully warm and subagents do zero network calls. This is what makes
massive parallelism safe — 20 subagents cannot accidentally DDoS
screener.in if none of them have network responsibilities.

Mirror the super-investor basket flow (`tools/screener_screen.py` →
`generate_analyses.py` → `rerank_with_docs.py` → `rerank_with_entry_timing.py`),
but swap the **universe source** from "fresh super-investor entries" to
"top N by market cap from screener.in" AND **add F&O contract metadata as
a first-class field** because the user primarily trades futures.

### Step A - build the universe

Goal: produce `data/topmcap_universe.json` listing the top N NSE tickers by
market cap, each with `{ticker, name, mcap_cr, screener_url}`.

Run, from the repo root:

```bash
python -m tools.universe_top_mcap --n 250 --out data/topmcap_universe.json
```

If `tools/universe_top_mcap.py` does not yet exist, create it with this
contract:

- Input: `--n` (default 250), `--out` (path), `--exchange` (default `NSE`).
- Source: screener.in custom screen ranked by market capitalisation desc.
  Use the screen-raw API:
  `https://www.screener.in/screen/raw/?sort=Market+Capitalization&order=desc&page=<P>`
  paginating until N tickers collected. Filter out symbols ending in
  patterns that indicate non-equity (preference shares like `*-PP`, REITs/
  InvITs unless `--include-reits` is passed).
- Reuse `screener_screen.py`'s `session`, `HEADERS`, retry/backoff, and
  `_to_num` helpers - import them, do not duplicate.
- Be polite: 1 req/sec, exponential backoff on 429/503.
- Cache page HTML to `data/screener_pages/<TICKER>.html` (same dir the
  super-investor pipeline uses - **shared cache**, never re-download a
  ticker that already has a >5 KB cached file unless `--refresh` is set).

### Step A.5 - enrich with F&O eligibility + lot data (MANDATORY)

The user trades **futures**, so every universe row must carry the
following extra fields BEFORE scoring begins:

```jsonc
{
  "ticker": "RELIANCE",
  "name": "Reliance Industries Ltd.",
  "mcap_cr": 1845230,
  "fno_eligible": true,                // true if symbol is in NSE F&O list
  "fno_underlying": "RELIANCE",        // NSE F&O symbol (may differ from BSE)
  "lot_size": 250,                     // current-month lot size
  "lot_size_next_month": 250,          // next-month lot (rolls show changes)
  "spot_price": 2890.50,               // CMP from screener
  "futures_price_curr": 2895.40,       // current-month futures LTP
  "futures_basis_pct": 0.17,           // (fut - spot)/spot × 100
  "contract_value_cr": 7.24,           // lot_size × futures_price (in ₹ Cr)
  "est_initial_margin_cr": 1.45,       // ~20% of contract value (Span+Exposure)
  "open_interest_lots": 28450,         // OI in current-month
  "oi_4w_change_pct": 8.3,             // 4-week OI trend
  "iv_atm_pct": 22.1                   // ATM IV (proxy for vol)
}
```

Run:

```bash
python -m tools.enrich_fno --in data/topmcap_universe.json \
  --out data/topmcap_universe.json
```

If `tools/enrich_fno.py` does not exist, create it. It must:

- **Source 1 (F&O list + lot size, MANDATORY):** download
  `https://archives.nseindia.com/content/fo/fo_mktlots.csv` once per day
  and cache to `data/nse_fno_lots.csv`. Every symbol present is F&O
  eligible. CSV columns: `SYMBOL`, `UNDERLYING`, `<MMM-YY>` lot sizes
  for the next 3 expiry months. Use the current-expiry column for
  `lot_size`.
- **Source 2 (futures quote, basis, OI, IV):** the NSE quote-derivative
  API at `https://www.nseindia.com/api/quote-derivative?symbol=<SYMBOL>`
  returns the futures chain. Requires session bootstrap with
  `https://www.nseindia.com/get-quotes/derivatives?symbol=<SYMBOL>`
  first to set cookies. Cache the JSON to `data/nse_fno_quotes/<SYMBOL>.json`
  with a 24-hour TTL.
- For non-F&O stocks: set `fno_eligible: false` and leave futures fields
  null. **DO NOT drop them from the universe** — they still count toward
  the cash basket.
- For F&O stocks where the quote API fails: log a warning and proceed
  with `fno_eligible: true` + lot size from the CSV but null futures
  fields. Don't fail the whole run for one bad fetch.
- Symbol mapping: screener tickers and NSE F&O symbols differ in some
  cases (e.g., `M&M` vs `MAHINDRAANDM`). Maintain a manual override
  table in the script (`SCREENER_TO_NSE_FNO = {...}`) and grow it as
  mismatches are discovered.
- Polite rate limit: NSE API 0.5 req/sec with retries on 401/403/429.
  A full F&O enrichment of ~200 eligible names = ~10 minutes.

### Step B - quick-score everything

Goal: produce `data/topmcap_ranked.json` with composite score (0-100) for
every stock in the universe, sorted descending.

Run:

```bash
python -m tools.score_universe --in data/topmcap_universe.json --out data/topmcap_ranked.json
```

If `tools/score_universe.py` does not exist, create it. It must:

- Reuse `screener_screen.py` parsers (`parse_top_ratios`,
  `parse_pros_cons`, `parse_growth_tables`, `parse_shareholding`,
  `parse_quarter_results`, `parse_sector_industry`) - import them, do not
  re-implement.
- Use this scoring framework (100-point scale, F&O-aware, same shape as
  the peer comparison work in `analyses/17a_KALYANKJIL_peer_comparison.md`):

  | Component | Weight | Inputs |
  |---|---:|---|
  | Growth | 22 | Sales 5y CAGR, Profit 5y CAGR, TTM YoY |
  | Quality | 18 | ROCE, ROE (5y avg), pros-cons net count |
  | Valuation | 13 | P/E vs sector median, P/B, PEG, dividend yield |
  | Balance sheet | 10 | D/E, interest coverage, cash conversion |
  | Institutional flow | 9 | FII Δ + DII Δ over last 4 quarters |
  | Promoter | 9 | Promoter holding level + pledged % (penalty) |
  | Momentum / consistency | 9 | 1y / 3y price CAGR vs Nifty 500 |
  | **F&O tradeability** | **10** | F&O eligible (+5), OI > 10k lots (+2), basis ±0.5% (+2), IV 15-35% (+1) |

  Note: F&O tradeability is a SEPARATE component (10 pts). A non-F&O
  stock can still score up to 90/100 on fundamentals alone.

- Persist score component breakdown per stock so re-ranking steps can
  apply deltas without recomputing.
- Tag each stock with sector + industry from screener for downstream
  sector-cap diversification + reporting.
- Carry through ALL F&O fields from Step A.5 into the ranked JSON
  unchanged (the deep-dive step needs them).

### Step C - produce the full-universe ranking files

Write **two** master files at this point:

1. `topmcap_full_ranking.md` — all N rows: `# | Ticker | Name | Sector |
   Mcap | Composite Score | F&O? | Lot size | Contract value | Est margin
   | Top 3 score drivers`. Sortable, scannable, no deep links yet.
2. `topmcap_fno_summary.md` — F&O-eligible subset only, sorted by
   composite score. Adds: `Futures basis | OI 4w Δ | IV ATM`. This is
   the **futures trader's quick-look table**.

Both files are interim audit trails — they exist BEFORE the deep-dive
fan-out starts so the user has something to look at while the parallel
batch job runs.

### Step C.5 - pre-fetch ALL documents (orchestrator-only, MANDATORY)

Before fanning out parallel subagents in Step D, the orchestrator must
download every concall transcript, investor presentation, and earnings
PDF for all N stocks into the local cache. This is the ONLY heavy
network step in the deep-dive phase, and it must complete fully before
Step D dispatches.

Why this matters: the parallel subagents in Step D read ONLY from local
files. If a subagent had to fetch from screener.in, 20 subagents × ~1
req/sec each = ~20 req/sec which gets us banned. **Pre-fetching in the
orchestrator with strict 1 req/sec rate-limiting is the safe pattern**
that lets Step D parallelise without hitting external rate limits.

Run:

```bash
python -m tools.prefetch_universe_docs \
  --ranked data/topmcap_ranked.json \
  --out-dir data/docs \
  --rate 1.0
```

If `tools/prefetch_universe_docs.py` does not exist, create it. It must:

- Iterate every ticker in the ranked JSON.
- For each ticker, reuse `tools/fetch_documents.py` to pull:
  - Latest 4 quarterly concall transcripts (PDFs)
  - Latest 2 investor presentations (PDFs)
  - Latest annual report (if available)
  - The screener.in concall AI-summary HTML
  - All cached to `data/docs/<TICKER>/`
- **Strict 1 req/sec rate limit** — this is the orchestrator-only safe
  zone, no parallelism here.
- Resumable: maintain `data/topmcap_prefetch_progress.json` keyed by
  ticker. Skip tickers already complete on re-run.
- ETA: ~3-6 docs × ~2 sec/doc × 250 stocks ≈ 25-50 min serial. Acceptable;
  happens once, then the cache is reusable.
- Failures: log and continue. Some smaller stocks have no concall
  archive — that's fine, the deep-dive subagent will note "no concall
  available" in its analysis.

After Step C.5, the local cache contains everything needed. Verify:

```bash
python -m tools.verify_cache_warm --ranked data/topmcap_ranked.json
```

Should print: `Cache warm: 250/250 tickers have screener page; 235/250
have ≥1 concall doc; 0 tickers blocking deep-dive.`

### Step D - deep-dive ALL universe stocks (PARALLEL via subagents)

Every stock in the universe gets its own analysis markdown. With N=250
and a serial pace of ~3-5 min/stock that would be ~17 hours — instead,
**fan the work out across 10-20 parallel subagents** so total wall-clock
drops to ~1-2 hours.

Output folder + naming (unchanged):

```
analyses_topmcap/<rank:03d>_<TICKER>.md
```

#### D.1 - plan the batches

Split the ranked universe into **batches of 12-25 tickers each**:

- Default: `batch_size = 15` → 250 stocks → ~17 batches.
- Each batch is a JSON file at `data/topmcap_batches/batch_<NN>.json`
  containing the ticker rows + their score breakdown + F&O fields.
- Distribute by **interleaving** rank, not contiguous chunks: batch 1
  gets ranks 1, 18, 35, ...; batch 2 gets 2, 19, 36, ... This keeps
  per-batch difficulty roughly equal (no batch ends up being all
  micro-caps with thin disclosure).

Run:

```bash
python -m tools.plan_deepdive_batches \
  --ranked data/topmcap_ranked.json \
  --batch-size 15 \
  --out-dir data/topmcap_batches
```

#### D.2 - dispatch parallel subagents (one per batch)

Use the `task` tool with `agent_type: "general-purpose"` and
`mode: "background"`. **Launch ALL subagents in a single response**
(multiple `task` tool calls in one assistant message) — they run truly
in parallel and the orchestrator (you) gets notified as each completes.

Subagent prompt template (use verbatim, substituting `<BATCH_FILE>` and
`<BATCH_NUM>`):

```
You are a deep-dive analysis subagent for the TradingAgents top-mcap
basket scan. Process every ticker in `<BATCH_FILE>` (a JSON list of
~15 stock rows with their score breakdowns and F&O metadata).

For each ticker, produce one markdown file at
`analyses_topmcap/<rank:03d>_<TICKER>.md` following the 14-section
schema documented in AGENTS.md (sections 1-12 always; sections 13-14
ONLY if `fno_eligible: true`).

Hard constraints:
1. NEVER make a network call. All data lives in:
   - `data/screener_pages/<TICKER>.html`  (parse with the helpers
     in tools/screener_screen.py)
   - `data/docs/<TICKER>/`  (concall transcripts, investor PPTs, AR)
   - The batch JSON itself (mcap, scores, F&O fields)
   If a required file is missing, write the section noting the gap
   ("No concall transcripts available in cache for this ticker") —
   do NOT try to fetch.
2. Read the AGENTS.md "When the user asks for a top-N-by-market-cap
   basket scan" section first for the exact analysis schema and rules.
3. Read `analyses/01_EIEL.md` as the canonical schema reference for
   sections 1-12.
4. Read `analyses/17_KALYANKJIL.md` Section 13 + the futures Q&A
   appendix as the canonical reference for sections 13-14 (F&O
   instrument card + cash-vs-futures decision).
5. Every Section 12 must end with the exact line:
   `FINAL TRANSACTION PROPOSAL: **BUY/HOLD/SELL**`
6. Per-ticker budget: ~3-5 minutes of work; aim for ~12-25 KB per
   analysis file. Quality over verbosity — terse evidence-cited
   analysis beats long prose.
7. After each ticker's MD is written, append the ticker name to
   `data/topmcap_batches/batch_<BATCH_NUM>_done.txt` (one ticker per
   line) — your subagent's progress file.
8. On any per-ticker failure (parse error, malformed cache, etc.),
   write a stub MD with whatever data IS available and a `## Failure
   note` section explaining what was missing. Do NOT abort the batch
   for one bad ticker.

Return a final summary:
   `BATCH <N> COMPLETE — written: X, partial: Y, failed: Z, elapsed: T min`
```

Dispatch shape (all in one response):

```
task(name="deepdive-batch-01", agent_type="general-purpose",
     mode="background", prompt=<filled-in template for batch 01>, ...)
task(name="deepdive-batch-02", agent_type="general-purpose",
     mode="background", prompt=<filled-in template for batch 02>, ...)
... one call per batch, all in the same assistant message ...
```

**Concurrency cap:** dispatch up to **20 subagents in parallel**. With
batch_size=15 and N=250 → ~17 batches → all fit in one wave. For
larger N (e.g., user asks for top 500 → ~34 batches), dispatch in two
waves of ~17 each, second wave starts once first wave is ~50% complete.

#### D.3 - monitor + collect

After dispatch, the orchestrator (you) waits for completion notifications.
For each notification:

- Call `read_agent` with the agent_id to retrieve the subagent's final
  summary string.
- Verify the batch's MD files actually exist on disk in
  `analyses_topmcap/` (a subagent claiming success without files
  written is a failure — never trust the summary alone).
- Update `data/topmcap_deepdive_progress.json`:
  `{batch_num: {status: complete|partial|failed, written: N, failed:
  [tickers], elapsed_min: T}}`.

If a batch reports >30% failures or any system-level error,
**re-dispatch just that batch** to a fresh subagent with the failed
tickers as the input list. Do NOT re-dispatch the entire run.

While waiting between notifications, do NOT call other tools — end the
turn and let the runtime notify you on completion. (Per the agent
guidelines: "tell the user you're waiting, then end your response with
no tool calls.")

#### D.4 - final coverage check

Once all subagent notifications are in:

```bash
python -m tools.verify_deepdive_coverage \
  --ranked data/topmcap_ranked.json \
  --analyses-dir analyses_topmcap
```

Should print: `Coverage: 250/250 tickers have analysis MD; 248 are
complete (sections 1-12+); 2 are partial (cache gaps noted in MD).`

If coverage is <100%, the orchestrator picks up the remaining tickers
itself (small enough now to do serially) and produces the final MDs
before moving to Step E.

### Per-stock analysis schema (referenced by Step D subagent prompt)

Each analysis file must include the following structure, extending the
12-section `analyses/01_EIEL.md` schema with **two new sections** for
F&O-aware research:

1. Snapshot (price, mcap, key ratios)
2. Why this stock made the top-N (mcap rank + composite score)
3. Quality scorecard (component breakdown, mirrors Step B weights — now
   8 components including F&O tradeability)
4. Growth profile
5. Latest quarter
6. Pros & cons (screener.in machine-generated)
7. Shareholding pattern + 4-quarter trend
8. Sector context + closest 3 listed peers
9. Bull / bear / neutral synthesis
10. Trader proposal — **CASH leg** (entry / stop / sizing)
11. Deep dive: latest concall + investor presentation
12. Final call: BUY / HOLD / SELL with `FINAL TRANSACTION PROPOSAL` line
13. **F&O instrument card (NEW, only if `fno_eligible`)** — must contain:
    - Lot size (current + next-month if changing)
    - Contract value at CMP
    - Est initial margin (Span+Exposure ~20%)
    - Current basis (futures premium/discount %)
    - Open Interest in lots + 4-week trend
    - ATM IV (proxy for option premium)
    - Suggested **futures position** sizing for ₹X capital (1×, 2×, 3×
      leverage scenarios with rupee P&L at ±10/20/30% stock moves)
    - Rollover cost estimate (annualised, based on average 1m basis)
    - Whether this name is suitable for futures (liquidity rating:
      excellent / acceptable / illiquid — based on OI > 50k / 10k / <10k
      lots respectively)
14. **Cash-vs-futures decision (NEW, only if `fno_eligible`)** — for
    this stock specifically, recommend whether the user should hold via
    cash, futures, or a hedged combo, given the thesis horizon (>6m =
    cash favoured; <3m = futures favoured) and their stated capital
    base. Cite sections 10 + 13 explicitly.

For non-F&O stocks: omit sections 13 + 14, end at section 12, and add a
note in Section 12 explaining "this name is cash-only — no NSE futures
contract available, so the user's preferred futures instrument is not on
the table."

### Step E - re-rank after reading docs (mandatory)

Run the existing doc-adjustment tool against the full universe:

```bash
python -m tools.rerank_with_docs --shortlist data/topmcap_ranked.json \
  --analyses-dir analyses_topmcap \
  --out data/topmcap_ranked_doc_adjusted.json
```

(Add `--shortlist` and `--analyses-dir` flags if `rerank_with_docs.py`
does not already accept them — it currently hard-codes the super-investor
paths; generalise it. The flag stays named `--shortlist` for backwards
compat but the input is now the full ranked universe.)

### Step F - re-rank with entry-timing

```bash
python -m tools.rerank_with_entry_timing \
  --in data/topmcap_ranked_doc_adjusted.json \
  --out data/topmcap_ranked_entry_adjusted.json
```

### Step G - master reports + ₹X allocation (TWO outputs)

Because the user mainly trades futures, produce **two** ranked allocation
files (not one):

1. **`topmcap_fno_top.md`** — F&O-eligible subset, top 15 by entry-
   adjusted score. Allocation table includes: rank | ticker | name |
   sector | mcap | score | Δ | call | **lot size** | **contract value**
   | **suggested # lots for the user's capital** | **est margin needed**
   | link to per-stock analysis. This is the user's primary working
   document.
2. **`topmcap_cash_top.md`** — full-universe top 15 by entry-adjusted
   score (F&O + cash-only mixed), ranked purely on quality. Allocation
   table includes: rank | ticker | name | sector | mcap | score | Δ |
   call | allocation amount | link. This is the cash-investor view (and
   the place to find quality non-F&O names that the futures top-15
   would miss).

For both:

- Lead with "What changed in the doc-adjusted re-ranking" (movers up /
  down, with one-line justification each).
- Default capital = ₹1 Cr unless the user specifies (e.g., "₹50 L
  capital"). Allocation formula: `3 + 9·norm`, clipped `[3,12]`,
  renormalised to sum 100. (Same as super-investor pipeline.)
- Call mapping by entry-adjusted score: `>=65 BUY`, `50-65 HOLD`, `<50
  AVOID/REJECT`.
- For the F&O file: also compute `# lots = floor(allocation_₹ /
  est_initial_margin_₹)` so the user has an actionable lot count, and
  flag any name where the smallest viable position (1 lot) exceeds the
  recommended allocation (i.e., the lot is too big for the basket sizing
  — happens with high-priced names like MARUTI/PAGEIND).

### Step H - report to the user

Summarise:

- The final top 15 **F&O basket** with one-line thesis each + total
  margin requirement vs user's capital
- The final top 15 **cash basket** for comparison, highlighting any
  high-quality non-F&O names that would otherwise be missed
- The biggest doc-adjusted movers across the full 250
- Sector mix of both baskets
- Paths to: `topmcap_fno_top.md` (futures master), `topmcap_cash_top.md`
  (cash master), `topmcap_full_ranking.md` (full 250 audit trail),
  `topmcap_fno_summary.md` (futures quick-look), `analyses_topmcap/`
  (per-stock files)
- Total elapsed wall-clock + cache hit rate

### Output structure (recap)

```
data/
  nse_fno_lots.csv                      # NSE F&O lot-size master (daily refresh)
  nse_fno_quotes/<SYMBOL>.json          # NSE futures quote cache (24h TTL)
  topmcap_universe.json                 # raw universe of N tickers + F&O fields
  topmcap_ranked.json                   # quick-scored, sorted desc
  topmcap_ranked_doc_adjusted.json      # post doc-evidence re-ranking
  topmcap_ranked_entry_adjusted.json    # post entry-timing re-ranking
  topmcap_prefetch_progress.json        # Step C.5 doc-fetch checkpoint
  topmcap_deepdive_progress.json        # Step D batch-status aggregator
  topmcap_batches/
    batch_01.json ... batch_NN.json     # per-subagent input manifests
    batch_01_done.txt ... batch_NN_done.txt  # per-subagent progress files
  screener_pages/<TICKER>.html          # SHARED cache with super-investor pipeline
  docs/<TICKER>/                        # SHARED transcripts + presentations cache
analyses_topmcap/
  001_<TICKER>.md ... <NNN>_<TICKER>.md # ONE FILE PER UNIVERSE STOCK
topmcap_full_ranking.md                 # all N stocks with scores + F&O fields
topmcap_fno_summary.md                  # F&O-eligible subset quick-look
topmcap_fno_top.md                      # FINAL futures basket (top 15) + lots/margin
topmcap_cash_top.md                     # FINAL cash basket (top 15)
```

### Hard rules specific to the top-mcap workflow

1. **Deep-dive every stock in the universe.** No shortlist, no tier
   cutoff. Parallel subagent dispatch (Step D.2) makes 250 deep-dives
   feasible in ~1-2 hours wall-clock instead of ~17 hours serial.
   Compute is not the constraint; completeness is.
2. **F&O eligibility + lot data is MANDATORY** for every row. Step A.5
   is not optional. If the NSE lot-size CSV download fails, abort and
   surface the error — do not proceed with a partial F&O picture.
3. **All network I/O happens in the orchestrator.** Steps A, A.5, and
   C.5 are the ONLY places where external HTTP requests are made, all
   with strict 1 req/sec rate limits. Step D parallel subagents must
   work purely from local cache. This is what makes 20-way parallelism
   safe — subagents cannot DDoS screener.in if none of them have
   network responsibilities.
4. **Pre-fetch (Step C.5) must complete BEFORE Step D dispatches.**
   Verify with `tools.verify_cache_warm` before launching subagents.
   Dispatching subagents against a cold cache will cause cascading
   failures.
5. **Always quick-score the FULL universe first** and produce
   `topmcap_full_ranking.md` + `topmcap_fno_summary.md` BEFORE Step D
   starts. These give the user something to look at while the parallel
   batch job runs.
6. **Share the screener cache** (`data/screener_pages/`,
   `data/docs/<TICKER>/`) with the super-investor pipeline. Never
   re-download a ticker already cached unless `--refresh` is passed.
7. **Subagent dispatch concurrency cap: 20 in parallel.** With
   batch_size=15 → 250 stocks fit in one wave of ~17 subagents. For
   larger N, run in waves (start wave 2 once wave 1 is ~50% complete)
   so the runtime never holds >20 active subagents.
8. **Dispatch all subagents in a single assistant message.** Multiple
   `task` tool calls in one response run in true parallel. Sequential
   `task` calls across multiple turns serialise the work and defeat
   the purpose.
9. **Never trust a subagent's success summary alone.** After each
   completion notification, verify that the expected MD files actually
   exist on disk (`analyses_topmcap/<rank>_<TICKER>.md`). A subagent
   reporting success without files written is a failure to be
   re-dispatched.
10. **Resumability is mandatory.** Steps A.5, C.5, and D all checkpoint
    after every ticker (or every batch in D) so a Ctrl-C / crash never
    loses more than one unit of work.
11. **F&O subset gets a SEPARATE final report** (`topmcap_fno_top.md`)
    in addition to the standard cash basket — the user's primary
    trading instrument is futures, and the F&O view must surface
    lot/margin numbers the cash view doesn't.
12. **Re-ranking with docs is mandatory** before producing any final
    top-15 file. The whole point of the deep-dive is reading the
    actual disclosure documents — quick-score alone is never the final
    word.
13. **All seven of the global Hard Rules below still apply per-stock**
    (no inventing data, end with `FINAL TRANSACTION PROPOSAL`, etc.).
    These bind the deep-dive subagents too — they MUST read AGENTS.md
    before producing analysis.
14. **If a stock's screener page returns empty / 404** (de-listed, name
    change, etc.), drop it from the universe with a logged reason; do
    NOT substitute a guess. If >5% of the universe drops, abort and
    ask the user.
15. **Symbol mismatch between screener and NSE F&O** is a known issue
    (e.g., `M&M` vs `MAHINDRAANDM`). Maintain the mapping table in
    `tools/enrich_fno.py` and grow it as misses are detected. A
    symbol that looks like it should be F&O but isn't matched by the
    CSV must be flagged for human review, not silently marked
    `fno_eligible: false`.

### What NOT to do (top-mcap workflow)

- Don't shortlist or tier the universe before deep-dive. Every stock
  gets its own analysis MD. The user has explicitly asked for full
  coverage.
- Don't dispatch deep-dive subagents BEFORE Step C.5 pre-fetch is
  verified complete. Cold-cache subagents will cascade-fail and waste
  parallel slots.
- Don't let subagents make network calls. Their prompt locks them to
  local-cache reads only. If a subagent reports "I had to fetch X from
  the internet", treat that batch as a failure and re-dispatch with a
  stricter prompt.
- Don't dispatch subagents one-at-a-time across multiple turns. They
  must all be launched in a single assistant message (multiple `task`
  tool calls in one response) for true parallelism.
- Don't exceed 20 concurrent subagents. Larger universes run in waves.
- Don't put the new analyses in `analyses/` — that folder is owned by
  the super-investor pipeline. Use `analyses_topmcap/` to keep them
  separate.
- Don't replace `superinvestor_top15.md` — the new master files are
  `topmcap_fno_top.md` + `topmcap_cash_top.md`. Both pipelines coexist.
- Don't run `tradingagents copilot` for the universe-level scan — that
  command is single-stock. The universe-level scoring is purely a
  screener.in fundamentals scan.
- Don't skip Step A.5 (F&O enrichment). The user trades futures
  primarily — analyses without F&O context are not actionable for
  them.
- Don't merge the F&O and cash final reports into one file. The
  decision criteria differ (margin/lot sizing vs ₹ allocation), and
  splitting them keeps each report scannable.
- Don't change the `analyses/01_EIEL.md`-style core schema (sections
  1-12). The new F&O sections (13 + 14) are ADDITIVE and only present
  for F&O-eligible names; they don't displace the existing structure.
- Don't poll subagents while waiting. End your turn after dispatch and
  let the runtime notify you on each completion. Polling burns context
  for no reason.

## Hard rules

1. **Never invent data.** Every fact in your analysis must trace back to
   `data_pack.md` or be flagged as inference.
2. **Never claim social-media sentiment data you don't have.** The yfinance
   feed has no Twitter/Reddit/Telegram. The Sentiment Analyst section must
   say so explicitly.
3. **Acknowledge news gaps.** If `data_pack.md` says "No news items returned",
   the News Analyst and Portfolio Manager sections must both call this out
   as the biggest single source of uncertainty.
4. **Use the symbol and date from `manifest.json`**, not what the user typed,
   if those differ. The Appendix of `ANALYSIS.md` should explain why.
5. **The Trader and Portfolio Manager sections must end with**
   `FINAL TRANSACTION PROPOSAL: **BUY/HOLD/SELL**` (uppercase, double-asterisks)
   for parser compatibility with the rest of the framework.
6. **Portfolio rating** must be exactly one of: `Buy`, `Overweight`, `Hold`,
   `Underweight`, `Sell` (matches `tradingagents/agents/schemas.py::PortfolioRating`).
7. **Disclaimer:** the final summary you give the user must include "this is
   research, not financial advice."

## What NOT to do

- Don't try to call the OpenAI / Anthropic / Google APIs - the user has no key.
- Don't run `tradingagents analyze` (that's the original interactive flow that
  needs an API key); use `tradingagents copilot` or `python -m copilot_runner.prepare_research`.
- Don't skip the runbook and freelance an opinion - the role structure is the
  point of the multi-agent framework.
- Don't modify `tradingagents/`, `cli/`, or `tests/` to make the analysis run -
  the data layer there is already what `copilot_runner` reuses.

## Useful files for reference

- `copilot_runner/prepare_research.py` - the orchestrator
- `copilot_runner/collect_data.py` - the data layer (yfinance + stockstats)
- `copilot_runner/prompts/*.md` - role-by-role prompt definitions
- `copilot_runner/validate_analysis.py` - the completeness checker
- `tradingagents/agents/schemas.py` - the original Pydantic schemas the manual
  output mirrors (PortfolioRating, TraderAction, ResearchPlan, TraderProposal,
  PortfolioDecision)
- `README.md` - human-facing project overview (see "Copilot CLI mode" section)
