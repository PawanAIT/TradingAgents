"""Phase 3b: Inject hand-crafted synthesis paragraphs (read by the agent from each
SUMMARY.md) into the top of Section 11 of each analysis MD file.

The SYNTHESIS dictionary below is what the agent wrote AFTER reading every
SUMMARY.md in data/docs/<TICKER>/.

Each synthesis is a structured 5-block read:
  - One-liner: what the docs reveal
  - Hard numbers from management
  - Refined bull case (concall-grounded)
  - Refined bear case (concall-grounded)
  - Doc-driven verdict adjustment (BUY / HOLD with caveats / etc.)
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANAL_DIR = ROOT / "analyses"


SYNTHESIS: dict[str, str] = {

"EIEL": """\
**One-liner from the docs:** EIEL is morphing from a pure-play water/wastewater EPC into a diversified renewables-EPC platform via the ₹311 Cr phased acquisition of Suyog Urja Ltd (51% upfront for ₹111 Cr, balance over 27 months). The Apr-2026 investor deck is the primary disclosure source — there was no separate Q4 FY26 concall transcript yet.

**Hard numbers from management:**
- **Consolidated order book ₹5,600 Cr** (water EPC ₹2,500 Cr + renewables EPC ₹1,900 Cr + O&M ₹1,200 Cr).
- IPP portfolio: 79 MW solar + 150 MWh BESS already operational.
- 55+ projects delivered, ~930 MLD capacity.
- Suyog Urja brings: 500+ MW wind EPC completed, 600 MW under execution, ~₹650 Cr standalone order book; FY26 (provisional) revenue ₹355 Cr, PAT ₹38 Cr; cumulative FY26-FY28 PAT target ~₹175 Cr; outstanding order book on 1-Apr-2028 to be ~₹1,090 Cr.
- Acquisition funding: 50:50 debt:equity, performance-linked consideration. Erstwhile promoter (20-yr industry vet) continues as Suyog CEO.

**Refined bull case (doc-grounded):**
- Headline 102% 5-yr profit CAGR isn't an artifact — order book of ₹5,600 Cr provides multi-year revenue visibility independent of any wind contribution.
- Asset-light, low/zero net debt at parent level — a quality marker for an EPC business that usually drowns in working capital.
- Wind segment entry diversifies away from one-government-program dependence (Jal Jeevan Mission, AMRUT etc.) which had been the implicit single-thread risk.

**Refined bear case (doc-grounded):**
- The deck does NOT contain a Q&A section, so analyst pushback isn't visible. Management has not yet faced a transcript-style grilling on Suyog integration.
- "50:50 debt:equity" funding for the ₹311 Cr acquisition will move EIEL from "low/zero net debt" to a leveraged balance sheet — a regime change.
- 1-yr stock return only +7% suggests the market is sceptical of the wind pivot; some of the bull case may have to be earned over 4-6 quarters.

**Doc-adjusted call:** **BUY** stays — but mentally flag this as a "compounder pivoting" rather than a "compounder steady-state." Add a check-in trigger after the first Q4 FY26 transcript / first post-Suyog quarter (likely Aug 2026).
""",

"NMDC": """\
**One-liner from the docs:** NMDC's Q3 FY26 investor presentation tells a classic late-cycle commodity story — best-ever quarterly production but realizations falling 13% YoY, compressing margins and PAT (-11% YoY). LIC's fresh entry is consistent with a deep-value, dividend-protection thesis rather than growth conviction. **No transcript was available on screener.in** — only the Feb-2026 investor deck.

**Hard numbers from management:**
- Q3 FY26 production 146.84 LT (best ever for any Q3, +10% YoY). 9M production 307.x LT (best ever 9M).
- Q3 revenue ₹7,486 Cr (+15% YoY) but EBITDA ₹2,504 Cr (margin 33% vs 43% YoY/38% prior quarter — clear compression).
- Q3 average sales realization ₹4,681/T vs ₹5,361/T YoY (-13%). Iron ore prices weakened.
- 9M FY26 PAT ₹4,371 Cr (+5% YoY).
- Best-ever quarterly EBITDA was ₹2,873 Cr (Q3 FY21). Best-ever quarterly PAT ₹2,109 Cr (Q3 FY21). Current is ~30% below those peaks despite higher volumes — the iron ore cycle is the entire swing factor.

**Refined bull case (doc-grounded):**
- Volumes are at all-time highs and government push for steel capacity (200 MT by 2030) is a structural underwriter.
- P/E 11 + ROE 26% + dividend yield + LIC ownership = a defensive, SOTP-friendly PSU at the cyclical trough.
- If iron ore realizations recover even partially, the operating leverage is huge — every ₹500/T realization gain at 320 LT annual production = ~₹1,600 Cr to EBITDA.

**Refined bear case (doc-grounded):**
- Margin is in a clear sequential downtrend (43% → 38% → 33% in three quarters) — the rate of decline matters more than the level for risk-managed positioning.
- PSU export curbs / royalty changes are policy risks not visible in the deck.
- LIC's entry could simply be index/balanced-fund rebalancing rather than active conviction — the "super-investor signal" here is the weakest in the basket.

**Doc-adjusted call:** **HOLD with a buy bias** — wait for one quarter of stabilising realizations before adding aggressively. The thesis is "iron ore bottom + production tailwind" and we don't yet have evidence of the bottom. Reduce position size if next quarter's realization falls below ₹4,400/T.
""",

"SEJALLTD": """\
**One-liner from the docs:** A small-cap architectural-glass turnaround (promoter Amrut Gada, CFO Chandresh Rambhia) with credible Q3 FY26 numbers but a yellow-flag balance sheet — promoter group has lent ₹100+ Cr to the company that hasn't been repaid yet. Sunil Singhania's Abakkus fund entered, betting on the turnaround.

**Hard numbers from management:**
- Q3 FY26 consolidated revenue ₹284.51 Cr, EBITDA ₹46.60 Cr (16.4% margin), operational PAT ₹17 Cr.
- 500+ customers, 150+ supply chain partners, India + UAE manufacturing.
- Total borrowings (incl. lease liabilities) ₹220-230 Cr — **of which a meaningful portion is promoter-group debt**, no firm timeline given for repayment.
- New product lines (digital printed glass, fire-rated glass via tie-up with a Spain technology partner) expected to contribute meaningfully **only from Q3 FY27** — revenue contribution is back-loaded.
- End markets called out: residential & commercial real estate, public infra, hospitals, financial institutions, data centers, labs.

**Refined bull case (doc-grounded):**
- A ~16% EBITDA margin on architectural glass is healthy; if data-center & high-security-zone end-markets accelerate, margin can expand further.
- Singhania (Abakkus) is among the savviest small-cap allocators in India — his entry is a strong signal in a name with no broking coverage.

**Refined bear case (doc-grounded):**
- **Promoter-group debt sitting on the books with no repayment schedule** is a governance flag — analysts on the call probed it directly and got vague answers.
- New high-value products won't materially contribute for ~4 quarters — the next 2 quarters could disappoint vs over-extrapolated growth expectations.
- Tender-based glass business has lumpy revenue — Q4 (real-estate completion season) is structurally good but Q1-Q2 of FY27 could be soft.

**Doc-adjusted call:** **BUY but with the floor allocation only (3% / ~₹3.4 L)** — the promoter-debt issue + back-loaded new-product ramp justify buying smaller than the score (67/100) would suggest. Re-rate up if the promoter debt is repaid or refinanced on transparent commercial terms in the next 2 quarters.
""",

"CEMPRO": """\
**One-liner from the docs:** Cemindia's Q4 FY26 concall is unambiguously bullish — management explicitly guided **₹25,000 Cr revenue in FY27 (vs FY26 ₹19,000 Cr standalone / ₹10,061 Cr consolidated, +25-33% growth)** with an order pipeline of **₹70,000 Cr in tender stage**. EBITDA margin already expanded ~170 bps in FY26 to 11.9% (Q4 hit 15.1%). This is among the cleanest doc-confirmed bull cases in the basket.

**Hard numbers from management:**
- FY26 revenue ₹10,061 Cr (+9% YoY), EBITDA ₹1,199 Cr (margin 11.9% vs 10.2% YoY).
- Q4 FY26: revenue +17% YoY, EBITDA ₹450 Cr (+66% YoY), EBITDA margin 15.1% (vs 10.7% YoY).
- PAT ₹373 Cr (+60% YoY); Net Debt ₹430 Cr; Networth ₹2,400 Cr; **debt-equity 0.18 — extremely conservative**.
- Orders secured FY26: ₹14,821 Cr.
- **Pipeline ₹70,000 Cr** in active tenders (marine, breakwater, dredging & reclamation, Vadhvan Port, Bangladesh, large-diameter tunnels, highways).
- **FY27 capex guidance ₹260 Cr.**
- Currently 90+ years of execution heritage; 4 overseas locations (UAE, Bangladesh, Sri Lanka).

**Refined bull case (doc-grounded):**
- This is one of the few stocks where management actually quantifies its FY27 guidance — and the math (₹19,000 Cr → ₹25,000 Cr) is +32%, well above the ranking model's TTM growth assumption.
- Margin expansion of 470 bps QoQ is structural (project mix shift to marine + tunnels — higher margin than highways), not one-off.
- Cohesion MK (Mukul Kacholia / family) is a high-conviction concentrated investor; their fresh entry is a strong signal.
- Conservatively financed (D/E 0.18) with growing operating cash flow — minimal financing risk.

**Refined bear case (doc-grounded):**
- **No dividend declared this year despite ₹598 Cr PAT** — analyst Nipurn Khemka explicitly probed; management response was unconvincing. Possible cash being conserved for working capital or M&A.
- Heavy Adani-group exposure was raised by an analyst — concentration to a single conglomerate is a known risk if Adani-group capex slows.
- ₹70,000 Cr pipeline is in tender stage — conversion ratio is unproven; even 25% conversion would be ₹17,500 Cr of new orders, but conversion can disappoint.

**Doc-adjusted call:** **Strong BUY** — keep the full 11% allocation (₹11 L). The doc confirms the thesis: explicit guidance + record margins + record book + ultra-low leverage + named super-investor.
""",

"STAR": """\
**One-liner from the docs:** Strides Pharma is in year 6-7 of a structural turnaround — Q3 FY26 transcript shows the strategic priorities (profitability, geo-diversification, balance sheet) playing out: **gross margins crossed 60%** for the quarter (an industry-leading level), debt/EBITDA is 1.59x (target ratios in sight), and Ex-US business (47% of mix) grew 20% YoY while US was muted on quota-allocation delays.

**Hard numbers from management:**
- Q3 FY26 revenue ₹11,946 Mn; growth +3.6% (subdued by institutional/access market); ex-institutional growth +8.6%.
- Gross margin Q3 ~60-61%; 9M gross margin ~59.8% — structural step-up.
- EPS ₹41.4 (run-rate); EBITDA growing.
- Net debt reduced ₹169 Cr (constant currency basis) in 9M FY26; total debt down ₹170 Cr.
- Debt/EBITDA 1.59x; 9M operating cash to EBITDA ratio ~70%.
- 9M capex ₹284 Cr (tangible + intangible); maintenance capex run-rate ₹100-125 Cr/year, rest is growth/acquisition spend.
- Pipeline of 60+ products to be launched.
- New North America CEO Peter Hardwick (heavyweight) joined to drive US recovery.
- ESG: S&P CSA score upped to 80 (+5 vs prior year).

**Refined bull case (doc-grounded):**
- 60%+ gross margin is a genuine industry-leading metric — implies pricing power on the regulated-market product mix.
- Debt deleveraging is on schedule; 1.59x debt/EBITDA → target ratios is the de-risking phase that re-rates pharma stocks structurally.
- Ex-US diversification is working (20% YoY growth in Q3) — reduces single-market dependence.
- ADIA's fresh entry validates the institutional-quality thesis (ADIA does deep due diligence on India-pharma; not a passive bet).

**Refined bear case (doc-grounded):**
- US quota allocations being delayed — management called this out as the reason for muted Q3 US growth. If FDA/quota issues persist, the thesis weakens.
- Donor funding for "access markets" is "subdued for 1-2 quarters" — explicitly admitted.
- 113% 5-yr profit CAGR (per Section 4) is partly off a low base (turnaround); steady-state growth could moderate to 15-20%.

**Doc-adjusted call:** **BUY** — keep the 8.9% / ₹8.9 L allocation. The doc materially strengthens the bull thesis (60%+ GM is a positive surprise vs the bare-bones screener data).
""",

"SCRIP-320351": """\
**One-liner from the docs:** True Colors' first-ever post-IPO concall (Nov 2025) — promoter Satish Panchani — establishes a **capex-light, recurring-revenue digital-printing & ink-supplies business** with 36-38% growth across all 3 verticals (machines, ink, paper/fabric). The math given is striking: **₹6 Cr capex generates ₹60 Cr revenue** — i.e., asset-turnover of 10x.

**Hard numbers from management:**
- H1 FY26 revenue grew >50% (specifics around the ₹92.8 Cr H1 base implied).
- EBITDA margin H1 FY26 = 16%, PAT margin = 10%.
- Order book in H2: 8 machines worth ~₹9 Cr in hand.
- Capex ₹6 Cr → revenue ₹60 Cr (10x asset turnover claim — very capital-light).
- Ink revenue +50% YoY (₹35 Cr H1 FY25 → larger H1 FY26).
- Printing capacity expanded 15% with 2 new machines installed; printing capacity utilisation 75%.
- Average machine selling price for viscose-printing demand: ~₹2 Cr.
- Strategy: machine sales pull through long-tail recurring ink, paper, spare-parts revenue (high margin).

**Refined bull case (doc-grounded):**
- Razor-and-blades model: machine sales pull through high-margin recurring consumables — explains the structurally high (16%) EBITDA margin.
- 10x asset turn implied means each ₹6 Cr of capex pays back inside 1 year — extraordinary unit economics if true.
- Mukul Agrawal's fresh entry is a "smart-money post-IPO" signal — he typically waits to see post-IPO execution.
- Demand inflection from textiles (viscose printing) is a real industry tailwind.

**Refined bear case (doc-grounded):**
- This is the FIRST post-IPO concall — there is no track-record of management hitting/missing prior guidance.
- 75% printing capacity utilisation already — the next leg of growth needs more capex (not just optimisation).
- Mcap ₹505 Cr means it's still a small-cap with low broker coverage; liquidity risk is real.
- No P/B or ROE history visible (recently listed) — the score had to rely heavily on the super-investor signal.

**Doc-adjusted call:** **BUY** at the 6.1% / ₹6.1 L allocation. The doc upgrades my conviction (clear unit economics + recurring revenue mix), but I'd cap the position until the second concall confirms the growth rate.
""",

"SHARDACROP": """\
**One-liner from the docs:** Sharda Cropchem's Q3 FY26 transcript shows a textbook agrochemical-distribution turnaround — **9M revenue +39% to ₹1,289 Cr, gross margin +220 bps to 34.9%, EBITDA Q3 +59% YoY, highest-ever annual PAT in 9M itself**, and the company is **net debt-free with ₹826 Cr cash**. The bull case is durable: a 1,070-product registration pipeline funded entirely by internal accruals.

**Hard numbers from management (R.V. Bubna, CMD; Shailesh Mehendale, CFO):**
- 9M FY26 revenue ₹1,289 Cr (+39% YoY); volume growth 14%.
- Q3 EBITDA ₹246 Cr (+59% YoY); EBITDA margin 19.1%.
- Gross margin expanded 220 bps to 34.9% — guided to remain at this level for FY26.
- Net debt-free; cash + liquid investments ₹826 Cr (31-Dec-2025).
- 9M capex ₹399 Cr; FY26 plan ₹500 Cr; FY27 capex guidance unspecified but trending similar.
- Capex earmarked for **registration of ~1,070 new products** (the moat).
- Working capital improved 48 days vs March-2025.
- Geographic growth driven by Europe + Latin America.
- Q4 is structurally the strongest quarter (seasonality) — and Q4 is still ahead.
- Management explicitly: "growth momentum to continue in Q4 FY26 and remain strong through FY27."

**Refined bull case (doc-grounded):**
- 1,070-product registration pipeline = decade-long moat in dossier-driven generics agrochem.
- Net cash + 19% EBITDA margin + 39% revenue growth is a rare combination — usually you get 2 of 3.
- Dolly Khanna's fresh entry rhymes with her playbook (cyclical commodity-adjacent businesses entering up-cycles).
- Industry destock (post-2023 inventory overhang) is largely cleared per management commentary — pricing slowly improving.

**Refined bear case (doc-grounded):**
- Capex-heavy registration model = ROCE drag if conversion to product launches slows. Analyst Ansh Shah explicitly probed the time-to-revenue for European registrations — management was non-specific.
- 5y ROE only 12% (Section 1) — registration capex is the reason, but it caps the compounding rate.
- FX risk: Latin America + Europe revenue is non-INR; ~10% INR depreciation in any year erases margin gains.

**Doc-adjusted call:** **BUY** — keep the 5.9% / ₹5.9 L allocation. The doc strongly confirms the thesis: net cash + product moat + cycle tailwind. Could be sized larger if user has agrochem-cycle conviction.
""",

"APTUS": """\
**One-liner from the docs:** Aptus' Q4/FY26 investor deck (May 2026) confirms a high-quality affordable-housing NBFC firing on all cylinders — **highest-ever quarterly disbursements ₹1,242 Cr (+21% QoQ, +17% YoY), AUM grew 29% YoY, FY27 AUM growth guidance 22-24%**, asset quality stable (GNPA <1.1%), and rated AA stable by both ICRA and CARE. Akash Bhanshali's fresh entry is consistent with his preference for high-quality compounders.

**Hard numbers from management (P. Balaji, MD):**
- Q4 FY26 disbursements ₹1,242 Cr (highest ever, +21% QoQ, +17% YoY).
- AUM growth ~29% YoY (5y profit CAGR 29% per Section 4 corroborates the trajectory).
- Net worth ₹5,060 Cr (vs ₹4,317 Cr); Borrowings ₹7,874 Cr (vs ₹6,847 Cr).
- Yield ~17.7%; Cost of borrowings ~9.0% (rising slightly QoQ).
- Asset quality: 30+ DPD stable; rated AA stable (ICRA + CARE).
- Q1 FY27 liquidity ₹2,061.7 Cr (well-funded); sanctions from banks ₹1,505 Cr available.
- FY27 AUM growth guidance: **22-24%**.
- Diversified funding mix (~80% term loans, balance NCDs/CP); avg tenure ~80 months.
- Rural / semi-urban / Tier-3 focus with branch expansion in newer states planned for FY27.

**Refined bull case (doc-grounded):**
- Affordable-housing NBFCs with AA-rated balance sheets and 22-24% guided AUM growth are rare — Aptus pays ~9% to borrow and lends at ~17.7% (~870 bps gross spread).
- Disbursements at a record AND asset quality holding = clean growth, not "buy growth with bad book."
- Bhanshali's entry validates the institutional-quality thesis.
- Liquidity is more than 3x next-quarter ALM needs (₹2,061 Cr vs ~₹600-700 Cr quarterly disbursement gap).

**Refined bear case (doc-grounded):**
- **Cost of borrowings has crept up from 8.7% → 9.0% over four quarters** — if RBI tightens further, NIM compression risk.
- 22-24% AUM growth requires sustained book-building; even small asset-quality slips at this growth rate create disproportionate provisioning.
- Affordable-housing competition is intensifying (HFCs + NBFC-MFIs + small finance banks all competing) — yield pressure is real.

**Doc-adjusted call:** **BUY** — keep 5.3% / ₹5.3 L allocation. The doc cleanly validates the thesis. Trim only if cost of borrowings crosses 9.5% on a sustained basis.
""",

"USHAMART": """\
**One-liner from the docs:** Usha Martin's Q4/FY26 earnings deck (Apr 2026) is a textbook quality-cyclical at a positive inflection — **revenue +6.2%, operating EBITDA +18.1%, EBITDA margin 19.1% (+190 bps), PAT +20.9%, ROCE 20.6% (+130 bps), and the company moved from net debt ₹63 Cr to net cash ₹332 Cr**. India Ratings upgraded to A+ stable. 3P India (a high-conviction value fund) entered fresh.

**Hard numbers from management:**
- FY26 revenue ₹3,691 Cr (+6.2% YoY).
- Operating EBITDA ₹705 Cr (+18.1%); EBITDA margin 19.1% (+190 bps from 17.2%).
- ROCE 20.6% (+130 bps from 19.3%).
- PAT ₹491 Cr (+20.9%).
- Operating cash flow ₹736 Cr (+36% from ₹541 Cr) — much faster than profit growth = working-capital release.
- Free cash flow ₹457 Cr after ₹198 Cr capex (capex < FCF — fully internally funded).
- **Net cash ₹332 Cr** (vs net debt ₹63 Cr in FY25).
- Gross debt ₹146 Cr (vs ₹338 Cr FY25) — sharp deleveraging.
- Net D/E -0.10 (negative = net cash).
- Long-term issuer rating upgraded to A+ stable (India Ratings, July 2025).
- FY27 focus: further inventory turn / receivable optimisation (more cash conversion).

**Refined bull case (doc-grounded):**
- 19% EBITDA margin on wire-rope/specialty steel is industry-leading — proof of mix shift toward high-value applications (offshore, mining, elevators).
- Net cash + ROCE 20% + 21% PAT growth + A+ rating = a 4-criterion quality compounder.
- Operating cash flow growing 6x faster than revenue = real working-capital improvement, not accounting noise.
- 3P India Equity Fund is one of India's most disciplined value-quality funds — their entry is a strong signal.

**Refined bear case (doc-grounded):**
- Revenue growth only 6.2% — most of the value creation is from margin/cash (which is finite). The next leg requires volume growth from end-markets (offshore wind, mining capex).
- P/E 28.8 already prices in margin gains — a P/E re-rating from here needs growth to accelerate.
- Steel/wire-rope is cyclical — if global mining/offshore capex slows in FY27, margin gains can reverse.

**Doc-adjusted call:** **BUY** — keep the 4.3% / ₹4.3 L allocation. Doc strongly confirms the quality compounder thesis. 3P India's signal is high-quality.
""",

"AKCAPIT": """\
**One-liner from the docs:** **No concall transcript or investor presentation was available on screener.in for AK Capital Services.** This is a small-cap merchant-banker / debt-capital-markets advisor — most companies in this niche don't host investor calls.

**What this means for the thesis:**
- We have to rely entirely on the screener-page fundamentals (Section 1-9 above) — there's no doc-grounded refinement available.
- The composite score (54.4/100) was driven mostly by valuation (P/E 10) and the Sanjiv Dhireshbhai Shah super-investor entry.
- Without management commentary, we can't validate forward growth, capex plans, or competitive positioning — this elevates the conviction risk.

**Doc-adjusted call:** **HOLD with starter-position bias** — keep the floor 4.1% / ₹4.1 L allocation but treat as research-pending. Look manually at the **annual report** (linked in screener Documents → Annual Reports) before adding more. Better suited to investors who already understand merchant banking economics.
""",

"IIFL": """\
**One-liner from the docs:** IIFL Finance's FY26 investor presentation (Apr 2026) reveals the textbook RBI-ban recovery — **PAT swung to ₹1,817 Cr in FY26 (+214% YoY) after the FY25 collapse**, AUM crossed ₹1.08 lakh Cr, gold loan AUM up 150% YoY to ₹52,581 Cr, and the company is pivoting to a **secured-only, capital-light, AI-led, co-lending-heavy model** for FY27. Ashish Dhawan's fresh entry is a vote on the recovery being structural.

**Hard numbers from management:**
- Q4 FY26: PAT ₹623 Cr (+24% QoQ); income ₹2,090 Cr (+51% YoY); pre-provision operating profit ₹1,173 Cr (+80% YoY); PBT ₹833 Cr (+169% YoY).
- FY26 (full year): PAT (pre-NCI) ₹1,817 Cr (+214% YoY); AUM ₹1.08 lakh Cr.
- **Gold loans: ₹52,581 Cr AUM (+150% YoY, +21% QoQ)** — clearly the recovery driver.
- Home Finance: ₹40,075 Cr (stable).
- MSME Loans: ₹4,410 Cr (down — being intentionally slowed).
- SCF (Supply Chain Finance): ₹390 Cr (slowed given market outlook).
- Co-lending partners signed: Punjab & Sindh Bank (Gold), DCB (Home/LAP), RBL (MSME); 4-5 PSU + private banks in active discussion.
- AI lead-gen engine generating ~₹1,000 Cr monthly pipeline; multilingual customer interface (22 languages).
- Sustainalytics ESG risk rating improved 19.1 (Low) from 25.9 (Medium).
- 4,829 branches; 4.6M+ customers.

**Refined bull case (doc-grounded):**
- 214% PAT recovery is real, not optical — pre-provision operating profit also +80% YoY (the cleanest measure).
- Gold loan business has more than doubled YoY post the RBI ban being lifted — the franchise is intact.
- Co-lending pivot = capital-light scaling — yields stay similar but RBI capital deployed is much less, juicing ROE.
- Dhawan's entry confirms institutional confidence in the recovery + governance reset.

**Refined bear case (doc-grounded):**
- Gold loan growth at 150% YoY is partly post-ban catch-up — base-effect tail will fade in 2-3 quarters.
- Company is intentionally shrinking unsecured (MSME, SCF) — this is good for risk but NEGATIVE for revenue growth optics in FY27.
- Total borrowings ₹69+ thousand crore — leverage is structurally high; another RBI action (gold LTV, KYC) would hurt disproportionately.

**Doc-adjusted call:** **BUY** — keep the 4.0% / ₹4.0 L allocation. The doc confirms the recovery is structural. Trim if RBI signals new gold loan tightening or if next quarter's gold loan QoQ growth turns negative.
""",

"CUMMINSIND": """\
**One-liner from the docs:** Cummins India's Q3 FY26 transcript (MD Shveta Arya, CFO Soma Ghosh) reveals a **clear sequential weakness** — Q3 sales -1% YoY and -4% QoQ, Power Gen domestic -16% YoY and -20% QoQ, PBT pre-exceptional -14% QoQ — which the score did not capture. Management still guides "double-digit revenue growth for FY26 AND FY27 (domestic)" but the Q3 print is the worst sequential read in 6 quarters.

**Hard numbers from management:**
- Q3 FY26 revenue ₹3,006 Cr (-1% YoY, -4% QoQ).
- Domestic ₹2,535 Cr (-2% YoY); Exports ₹471 Cr (+2% YoY but -14% QoQ).
- PBT pre-exceptional ₹719 Cr (+7% YoY but **-14% QoQ**).
- Power Gen domestic ₹1,069 Cr (**-16% YoY, -20% QoQ**) — the biggest weak spot.
- Distribution business ₹939 Cr (+26% YoY) — only segment growing well.
- Industrial segment also weak (delayed monsoons hurt excavator sales).
- Exports: Gulf region cancellations/delays (specifically called out as a headwind).
- FY26 guidance: double-digit revenue growth (will need a strong Q4 to deliver).
- FY27 guidance: double-digit revenue growth in domestic; exports remain mixed.
- **Data centre pipeline "building out very well"** post tax incentives — explicitly cited as a future growth driver.
- Government capex announcements appreciated; waiting for actual project flow conversion.
- Gross margin improvement was a "lot of effort with suppliers" — sustainable.

**Refined bull case (doc-grounded):**
- Data centre tailwind is real and quantifiable — Cummins is a primary beneficiary (gensets for DC backup).
- Distribution business +26% YoY is a high-margin, recurring-revenue annuity — a structural quality marker.
- LIC's entry is consistent with deep-cycle conviction; FY27 government-capex flow could re-accelerate.
- Gross margin improvement is structural per management — long-term margin expansion thesis intact.

**Refined bear case (doc-grounded):**
- **Q3 sequential decline across revenue, segments, and PBT is real** — the screener TTM growth metric (22% 5y CAGR) did NOT pick this up; the data is still in the rear-view.
- **P/E 64 leaves zero margin for execution missing** — a single weak quarter post-LIC entry could cause sharp de-rating.
- Gulf cancellations + delayed monsoon = export AND industrial both having a weak Q3-Q4.
- Power Gen 20% QoQ decline is alarming for a "stable" business.

**Doc-adjusted call:** **HOLD** (downgrade from BUY) — keep allocation at the floor (4.0% / ₹4.0 L), DO NOT add until Q4 FY26 print confirms the FY26 double-digit guidance was met. The combination of P/E 64 + sequential decline + LIC (slow-rebalance) entry argues for patience over conviction.
""",

"FINBUD": """\
**One-liner from the docs:** Finbud (Finance Buddha)'s Dec-2025 concall (CFO Parag Agarwal hosted by Go India Advisors) introduces a **loan-distribution-channel business** (digital + agent network) — H1 FY26 revenue ₹139 Cr at 6.5% EBITDA margin, +36-38% growth across all verticals, with management guiding ~35% growth for FY26. Ashish Kacholia + Suresh Kumar Agarwal both entered fresh — Kacholia rarely enters small-caps without a strong thesis.

**Hard numbers from management (Parth Pandya & Parag Agarwal):**
- H1 FY26 revenue ₹139 Cr.
- EBITDA ₹9 Cr (margin 6.5%); PAT ₹5.1 Cr (margin 3.7%).
- Growth ~36-38% across all three verticals.
- Targeting ~35% revenue growth for FY26 vs FY25.
- Business mix: ~85% physical (agent network), ~15% digital (growing fast).
- Comparable players (Lucky Securities reference) at 10% PAT margin → implied "we have headroom to triple PAT margin."
- Founded 2012; targets borrowers who want choice in lender (multi-bank funnel).
- Bank partnerships: provides "high-quality customer base" and variable acquisition channel for banks.
- AI/data targeting being built — costs are in marketing line; operating leverage will kick in as digital share grows.

**Refined bull case (doc-grounded):**
- Loan distribution is a capital-light, high-asset-turn business — if scale is achieved, margin can structurally expand from 6.5% to 10%+ (peer benchmark).
- Kacholia is among the best small-cap stock-pickers in India — his entry is a high-conviction signal for a sub-₹250 Cr mcap name.
- Banks are aggressively chasing third-party distribution — secular tailwind for the business model.

**Refined bear case (doc-grounded):**
- 6.5% EBITDA margin is THIN — comparing to peers at 10% means current execution has room but the path isn't proven.
- ₹247 Cr mcap with thin margins = limited absolute earnings; one bad quarter or one bank cutting rates can cut PAT in half.
- Heavy dependence on bank partner economics — if banks insource distribution or change commission rates, the model gets squeezed.
- P/E 25.3 on a 3.7% PAT margin small-cap = priced for perfection.

**Doc-adjusted call:** **BUY but with starter / floor allocation only** — keep 3.9% / ₹3.9 L (already at floor). The doc validates the model BUT not the price. If margin expands toward 10% over 4 quarters, this is a multi-bagger; if it doesn't, P/E re-rates down. Position sizing reflects this binary nature.
""",

"YAAP": """\
**One-liner from the docs:** **No concall transcript or investor presentation was available on screener.in for Yaap Digital.** This is a small-cap recently-listed digital media / advertising company — most newly-listed micro-caps in this sector don't yet host investor calls.

**What this means for the thesis:**
- We rely entirely on the screener-page fundamentals — no transcript or guidance to refine the bull/bear case.
- The composite score (53.3/100) included a strong super-investor signal from Mukul Agrawal — his entry alone is worth respecting.
- No analyst Q&A means we can't see what the Street worries about — invisible bear case is itself a risk.

**Doc-adjusted call:** **HOLD with starter position** — keep the floor 3.5% / ₹3.5 L allocation but treat as a "trust-the-investor" trade rather than a doc-confirmed thesis. Watch for the first investor presentation or earnings call (likely after the FY26 annual results) before adding.
""",

"COFORGE": """\
**One-liner from the docs:** Coforge's FY26 fact sheet & web presentation (May 2026) is one of the cleanest large-cap IT-services bull cases in the basket — **FY26 revenue $1,870M (+29.2% YoY), EBIT margin +370 bps to 14.4%, PAT $177M (+82% YoY), executable order book next-12-months $1.75B (+16.4% YoY), and FY27 guidance for >20.5% EBITDA margin** (vs current 18.5%). CEO Sudhir Singh is explicitly positioning Coforge as the **AI-native engineering services** play.

**Hard numbers from management (CEO Sudhir Singh):**
- FY26 revenue $1,870M (+29.2% YoY USD; +35.9% INR).
- FY26 EBITDA $347M (+68.2% YoY USD); EBITDA margin +431 bps.
- FY26 EBIT $269.6M (+73.7% YoY USD); EBIT margin +370 bps to **14.4%**.
- FY26 PAT $177.4M (+82.1% YoY USD).
- Q4 FY26 fresh order intake **$648M (5 large deals)**; FY26 total fresh intake $2,262M.
- Executable order book over next 12 months **$1.75B** (vs $1.51B YoY, +16.4%).
- Cash & equivalents $10,936 Cr; Borrowings $3,997 Cr (manageable leverage).
- Headcount 35,77x (slight growth; AI is offsetting headcount-led growth).
- FY27 explicit guidance: "robust revenue growth + EBITDA >20.5%."
- Verticals: BFSI, Insurance, Travel/Transport, Healthcare/Life Sciences.
- AI playbook: enterprise agentic AI SDLC, AI-ready data pipelines, FDE (forward-deployed engineer) model.

**Refined bull case (doc-grounded):**
- $1.75B executable order book = **>2 quarters of revenue locked in** — the highest visibility in the IT-services basket.
- 370 bps EBIT margin expansion in a single year is rare for a $1B+ IT-services firm — implies durable AI-driven productivity gains.
- Management guidance for >20.5% EBITDA margin in FY27 (current 18.5%) implies another ~200 bps expansion — the trajectory is explicit.
- ADIA's fresh entry is high-quality (long-duration sovereign capital tends to enter on multi-year visibility, not momentum).

**Refined bear case (doc-grounded):**
- P/E 33.6 already prices in much of the FY27 margin and growth optimism — execution risk is asymmetric (downside on a miss > upside on a beat).
- US tech-services demand is the macro swing factor — if discretionary spend cuts hit Q1-Q2 FY27, even $1.75B book gets re-paced.
- Fresh order intake in Q4 was $648M vs $593M in Q3 — sequential growth is decelerating slightly.
- 5 large deals in Q4 = concentration risk if any single client de-scopes.

**Doc-adjusted call:** **BUY** — keep the 3.4% / ₹3.4 L allocation. Doc cleanly validates the AI-native repositioning + margin expansion thesis. Could be sized larger by IT-services-overweight investors.
""",
}


def inject(md_text: str, ticker: str, synthesis: str) -> str:
    """Insert/replace the 'Synthesised view from the docs' subsection at the top of section 11."""
    # Remove any prior version of this subsection
    md_text = re.sub(
        r"\n### 🧠 Synthesised view from the docs \(agent's read\).*?(?=\n### |\n## )",
        "\n",
        md_text,
        flags=re.S,
    )
    # Find section 11 header and insert the synthesis right after it
    m = re.search(r"(## 11\. Deep dive — latest concall & investor presentation\n)", md_text)
    if not m:
        return md_text
    block = (
        "\n### 🧠 Synthesised view from the docs (agent's read)\n\n"
        + synthesis.rstrip()
        + "\n"
    )
    insert_at = m.end()
    return md_text[:insert_at] + block + md_text[insert_at:]


def main() -> int:
    files = sorted(ANAL_DIR.glob("[0-9][0-9]_*.md"))
    print(f"Injecting agent synthesis into {len(files)} files...")
    for f in files:
        m = re.match(r"\d+_(.+)\.md$", f.name)
        if not m:
            continue
        ticker = m.group(1)
        synthesis = SYNTHESIS.get(ticker)
        if not synthesis:
            print(f"  [skip] {ticker}: no synthesis defined")
            continue
        md = f.read_text(encoding="utf-8")
        md = inject(md, ticker, synthesis)
        f.write_text(md, encoding="utf-8")
        print(f"  [OK]   {ticker}: synthesis injected ({len(synthesis)} chars)")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
