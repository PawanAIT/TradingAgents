"""
Step H - apply a geopolitical overlay to the BUY basket and re-rank.

Each BUY ticker is tagged with one of a small set of geopolitical buckets
(see GEO_BUCKETS below) keyed off the May 2026 macro regime:

  1. Iran war + Strait of Hormuz disruption -> Brent $86-100, possible $120-150 spike
  2. India-Pakistan tensions (Operation Sindoor) -> defense + telecom + capex bid
  3. Trump tariff regime (10% global, 145% on China rolled to ~30%) -> India = China+1 winner
  4. Russia-Ukraine fragile ceasefire -> mild metals tailwind from reconstruction
  5. India defense budget Rs.7.8 L Cr, +15% YoY, 75% domestic floor

Bucket -> delta mapping (added to adj_score):

  DEFENSE_CORE       +6   HAL, MAZDOCK, SOLARINDS, BHARATFORG (heavy defense exposure)
  DEFENSE_ADJ        +4   CGPOWER (defence-grade T&D + railways)
  ENERGY_TRANSITION  +4   WAAREEENER, PREMIERENE, ADANIPOWER, APARINDS
  CAPEX_CORE         +3   POLYCAB, KEI, CUMMINSIND, NBCC, APLAPOLLO, ASHOKLEY, KEC
  METALS_HORMUZ      +3   NATIONALUM, NMDC, HINDZINC, LLOYDSME, JSL
  VOL_BENEFICIARY    +3   MCX, BSE, ANGELONE
  SPECIALTY_CHEM     +3   PIIND
  TELECOM_DEFENSIVE  +2   INDUSTOWER
  FMCG_DEFENSIVE     +1   VBL, GODFRYPHLP
  ELECTRONICS_PLI    +1   DIXON
  AUTO_EV_HEDGE      +1   SONACOMS, KPITTECH (EV/auto-tech upside if oil stays high)
  AC_DEFENSIVE       +1   BLUESTARCO
  IT_NEUTRAL          0   PERSISTENT, LTM, COFORGE, OFSS (INR weak +ve, H-1B -ve cancel)
  PHARMA_NEUTRAL      0   ZYDUSLIFE, LUPIN, NATCOPHARM, TORNTPHARM
  AUTO_COMP_NEUTRAL   0   UNOMINDA
  INSURER_DOWN       -1   LICI (equity AUM hit but defensive franchise)
  TVSMOTOR           -1   2W demand hit but Iqube EV softens it
  AMC_DOWN           -2   KFINTECH, CAMS, NAM-INDIA, 360ONE, ANANDRATHI
  HEROMOTOCO         -3   most oil-elastic 2W in basket, no EV hedge yet
  KALYANKJIL         -3   gold spike good for revenue but bad for unit demand + margin
  REALTY_DOWN        -3   PHOENIXLTD, OBEROIRLTY, LODHA  (rate-stays-higher headwind)
  OMC_DOWN           -5   BPCL, HINDPETRO  (under-recovery returns above $90 Brent)

Allocation formula reused unchanged (clip(3 + 9*norm, 3, 12), renormalised to 100%).

Output:
  next250_buy_basket_geo.md  - side-by-side: doc-adj rank vs geo-adj rank, allocations, movers
  data/next250_buy_basket_geo.json  - machine-readable

Usage:
  python -m tools.apply_geopolitical_overlay \\
      --ranked-adjusted data/next250_ranked_doc_adjusted.json \\
      --out-md  next250_buy_basket_geo.md \\
      --out-json data/next250_buy_basket_geo.json \\
      --capital 10000000
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from datetime import datetime


GEO_BUCKETS: dict[str, tuple[str, int, str]] = {
    # ticker: (bucket, delta, rationale)
    "HAL":        ("DEFENSE_CORE",      +6, "Tejas Mk1A + chopper order book + Operation Sindoor"),
    "MAZDOCK":    ("DEFENSE_CORE",      +6, "P75I submarine pipeline + warship orders"),
    "SOLARINDS":  ("DEFENSE_CORE",      +6, "Explosives & ammo - direct beneficiary of war + budget"),
    "BHARATFORG": ("DEFENSE_CORE",      +5, "Artillery forging + ATAGS programme"),
    "CGPOWER":    ("DEFENSE_ADJ",       +4, "Defence-grade T&D + railway capex"),

    "WAAREEENER": ("ENERGY_TRANSITION", +4, "Solar capex accelerated by energy security narrative"),
    "PREMIERENE": ("ENERGY_TRANSITION", +4, "Solar cells + EV-charging infra build"),
    "ADANIPOWER": ("ENERGY_TRANSITION", +4, "Coal-power realisations rise as imported coal/LNG up"),
    "APARINDS":   ("ENERGY_TRANSITION", +4, "Power conductors + transformer oils for grid build-out"),

    "POLYCAB":    ("CAPEX_CORE",        +3, "Cables for grid + housing + railways capex cycle"),
    "KEI":        ("CAPEX_CORE",        +3, "Cables - same capex theme, lower base"),
    "CUMMINSIND": ("CAPEX_CORE",        +3, "Diesel/gas gensets + data-centre capex"),
    "NBCC":       ("CAPEX_CORE",        +3, "Govt construction order book + redevelopment"),
    "APLAPOLLO":  ("CAPEX_CORE",        +3, "Structural steel tubes for infra + housing"),
    "ASHOKLEY":   ("CAPEX_CORE",        +2, "Defence vehicles + bus orders, but CV cycle oil-sensitive"),
    "KEC":        ("CAPEX_CORE",        +3, "T&D + railway infra EPC"),

    "NATIONALUM": ("METALS_HORMUZ",     +3, "Aluminium prices firm on global energy cost rise"),
    "NMDC":       ("METALS_HORMUZ",     +3, "Iron ore - China stim demand + reconstruction theme"),
    "HINDZINC":   ("METALS_HORMUZ",     +3, "Zinc demand from infra/galvanising"),
    "LLOYDSME":   ("METALS_HORMUZ",     +3, "Captive iron ore - leveraged play"),
    "JSL":        ("METALS_HORMUZ",     +3, "Stainless steel - capex + defence/railway demand"),

    "MCX":        ("VOL_BENEFICIARY",   +3, "Higher commodity vol = higher contract volumes"),
    "BSE":        ("VOL_BENEFICIARY",   +3, "Equity vol + option turnover spike"),
    "ANGELONE":   ("VOL_BENEFICIARY",   +3, "Retail F&O activity rises with vol regime"),

    "PIIND":      ("SPECIALTY_CHEM",    +3, "China+1 in agrochem CSM continues"),

    "INDUSTOWER": ("TELECOM_DEFENSIVE", +2, "Defensive cash-flow, Bharti tower-densification"),

    "VBL":        ("FMCG_DEFENSIVE",    +1, "Beverage staples; fuel cost passes through to distribution"),
    "GODFRYPHLP": ("FMCG_DEFENSIVE",    +1, "Cigarettes - inelastic demand, defensive"),

    "DIXON":      ("ELECTRONICS_PLI",   +1, "Electronics PLI tailwind from China decoupling"),

    "SONACOMS":   ("AUTO_EV_HEDGE",     +1, "EV components - oil shock accelerates EV transition"),
    "KPITTECH":   ("AUTO_EV_HEDGE",     +1, "Auto software / EV stack - secular regardless of cycle"),

    "BLUESTARCO": ("AC_DEFENSIVE",      +1, "Summer AC + cold-chain capex; oil margin squeeze limited"),

    # IT - INR weakness +ve, H1-B/visa risk -ve, net flat
    "PERSISTENT": ("IT_NEUTRAL",         0, "Weak INR boosts EPS; offset by client budget cuts in tariff regime"),
    "LTM":        ("IT_NEUTRAL",         0, "Same as above; large-cap cycle"),
    "COFORGE":    ("IT_NEUTRAL",         0, "Same; mid-cap niche-vertical"),
    "OFSS":       ("IT_NEUTRAL",         0, "Banking software niche, defensive"),

    # Pharma - INR weakness +ve, US pharma tariff tail-risk -ve, net flat
    "ZYDUSLIFE":  ("PHARMA_NEUTRAL",     0, "Generics export; trump pharma tariff tail risk"),
    "LUPIN":      ("PHARMA_NEUTRAL",     0, "US generics; same tail risk"),
    "NATCOPHARM": ("PHARMA_NEUTRAL",     0, "Niche complex generics"),
    "TORNTPHARM": ("PHARMA_NEUTRAL",     0, "Domestic-tilted, less US tariff sensitivity"),

    "UNOMINDA":   ("AUTO_COMP_NEUTRAL",  0, "Auto components - mixed: 2W down, EV up"),

    "LICI":       ("INSURER_DOWN",      -1, "Equity AUM hit if Nifty grinds lower; defensive franchise"),

    "TVSMOTOR":   ("TVS_NEUTRAL",       -1, "2W oil-sensitive but Iqube EV scooter is genuine hedge"),

    "KFINTECH":   ("AMC_DOWN",          -2, "AUM + RTA fees correlated to equity flows"),
    "CAMS":       ("AMC_DOWN",          -2, "MF RTA - same"),
    "NAM-INDIA":  ("AMC_DOWN",          -2, "Nippon AMC - direct AUM"),
    "360ONE":     ("AMC_DOWN",          -2, "Wealth mgmt fee on AUM"),
    "ANANDRATHI": ("AMC_DOWN",          -2, "Wealth mgmt fee on AUM"),

    "HEROMOTOCO": ("AUTO_2W_OIL",       -3, "Most oil-elastic 2W demand; no EV hedge yet"),

    "KALYANKJIL": ("DISCRETIONARY_OIL", -3, "Gold spike supports revenue but unit demand + margin hit"),

    "PHOENIXLTD": ("REALTY_RATE",       -3, "Mall + premium retail rate sensitive"),
    "OBEROIRLTY": ("REALTY_RATE",       -3, "Premium residential rate sensitive"),
    "LODHA":      ("REALTY_RATE",       -3, "Premium residential rate sensitive"),

    "BPCL":       ("OMC_UNDER_RECOVERY", -5, "Above ~$90 Brent, govt holds retail prices = under-recovery"),
    "HINDPETRO":  ("OMC_UNDER_RECOVERY", -5, "Same dynamic - downstream OMC margin trap"),
}


def fmt_inr(x):
    if x is None:
        return "-"
    return f"{x:,.0f}"


def fmt_lakh(x):
    if x is None:
        return "-"
    return f"Rs.{x / 1e5:,.2f}L"


def compute_allocations(rows: list[dict], capital: float, score_key: str) -> None:
    if not rows:
        return
    scores = [r[score_key] for r in rows]
    lo, hi = min(scores), max(scores)
    span = max(hi - lo, 1e-6)
    weights = [3 + 9 * ((s - lo) / span) for s in scores]
    weights = [max(3, min(12, w)) for w in weights]
    total_w = sum(weights)
    for r, w in zip(rows, weights):
        r["weight"] = w
        r["alloc_inr"] = w / total_w * capital


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ranked-adjusted", required=True,
                    help="Path to <universe>_ranked_doc_adjusted.json from Step E")
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--capital", type=float, default=10_000_000.0)
    args = ap.parse_args()

    rows = json.loads(Path(args.ranked_adjusted).read_text(encoding="utf-8"))
    buys = [r for r in rows if r.get("verdict") == "BUY"]
    print(f"[H] starting overlay on {len(buys)} BUY-rated stocks")

    # Annotate with bucket / geo_delta
    untagged = []
    for r in buys:
        tag = GEO_BUCKETS.get(r["ticker"])
        if tag is None:
            untagged.append(r["ticker"])
            r["geo_bucket"] = "UNTAGGED"
            r["geo_delta"] = 0
            r["geo_rationale"] = ""
        else:
            r["geo_bucket"] = tag[0]
            r["geo_delta"] = tag[1]
            r["geo_rationale"] = tag[2]
        r["adj_score_geo"] = r["adj_score"] + r["geo_delta"]

    if untagged:
        print(f"  [WARN] no geo-bucket tag for: {untagged}")

    # Snapshot pre-overlay rank for movers diff
    buys_pre = sorted(buys, key=lambda r: (r["adj_score"], r.get("score_total") or 0),
                      reverse=True)
    pre_rank = {r["ticker"]: i + 1 for i, r in enumerate(buys_pre)}
    pre_alloc = []
    for i, r in enumerate(buys_pre):
        pre_alloc.append({**r})
    compute_allocations(pre_alloc, args.capital, "adj_score")
    pre_alloc_by_ticker = {r["ticker"]: r["alloc_inr"] for r in pre_alloc}

    # Re-sort by geo-adjusted score
    buys_post = sorted(buys, key=lambda r: (r["adj_score_geo"], r["adj_score"],
                                            r.get("score_total") or 0),
                       reverse=True)
    compute_allocations(buys_post, args.capital, "adj_score_geo")
    for i, r in enumerate(buys_post, 1):
        r["geo_rank"] = i
        r["pre_rank"] = pre_rank[r["ticker"]]
        r["pre_alloc_inr"] = pre_alloc_by_ticker[r["ticker"]]
        r["alloc_delta_inr"] = r["alloc_inr"] - r["pre_alloc_inr"]
        r["rank_delta"] = r["pre_rank"] - r["geo_rank"]  # +ve = moved UP

    # Persist JSON
    Path(args.out_json).write_text(json.dumps(buys_post, indent=2),
                                   encoding="utf-8")
    print(f"  wrote {args.out_json}")

    # Build MD
    capital_lakh = args.capital / 1e5
    movers_up = sorted([r for r in buys_post if r["rank_delta"] > 0],
                       key=lambda r: r["rank_delta"], reverse=True)[:10]
    movers_down = sorted([r for r in buys_post if r["rank_delta"] < 0],
                         key=lambda r: r["rank_delta"])[:10]
    n_up = sum(1 for r in buys_post if r["geo_delta"] > 0)
    n_flat = sum(1 for r in buys_post if r["geo_delta"] == 0)
    n_down = sum(1 for r in buys_post if r["geo_delta"] < 0)

    lines = [
        "# Next 250 - BUY basket re-ranked with May 2026 geopolitical overlay",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_  ",
        f"_Universe: {len(buys_post)} BUY-rated stocks (carried over from Step G)._  ",
        f"_Geo overlay: **{n_up} positive / {n_flat} neutral / {n_down} negative** delta._  ",
        f"_Capital base: Rs.{capital_lakh:,.0f} Lakh (Rs.{args.capital/1e7:.2f} Cr) "
        f"- 100% deployed across BUY names, **re-weighted on geo-adj score**._",
        "",
        "## How this overlay was applied",
        "",
        "Each BUY ticker was tagged with **one** of these geopolitical buckets, "
        "based on the five themes driving Indian markets in May 2026 "
        "(Iran war + Hormuz, India-Pak tension, Trump tariffs, Russia-Ukraine "
        "fragile ceasefire, ₹7.8 L Cr defence budget):",
        "",
        "| Bucket | Delta | Stocks |",
        "|---|---:|---|",
    ]
    bucket_groups: dict[str, list[str]] = {}
    bucket_delta: dict[str, int] = {}
    for r in buys_post:
        bucket_groups.setdefault(r["geo_bucket"], []).append(r["ticker"])
        bucket_delta[r["geo_bucket"]] = r["geo_delta"]
    for b in sorted(bucket_groups, key=lambda k: bucket_delta[k], reverse=True):
        tickers = ", ".join(f"`{t}`" for t in bucket_groups[b])
        lines.append(f"| {b} | {bucket_delta[b]:+d} | {tickers} |")

    lines += [
        "",
        "Adjusted score formula: `adj_score_geo = adj_score + geo_delta`. "
        "Allocation formula unchanged: `weight = clip(3 + 9*norm, 3, 12)`, "
        "renormalised so basket = 100%.",
        "",
        "## New BUY basket (sorted by geo-adjusted score)",
        "",
        "| New # | Old # | Δ | Ticker | Sector | Adj | Geo Δ | Adj+Geo | Alloc | Δ Alloc | F&O? |",
        "|---:|---:|:---:|---|---|---:|---:|---:|---:|---:|:---:|",
    ]
    for r in buys_post:
        sector = (r.get("sector") or "-")[:18]
        rd = r["rank_delta"]
        if rd > 0:
            arrow = f"↑{rd}"
        elif rd < 0:
            arrow = f"↓{-rd}"
        else:
            arrow = "="
        ad = r["alloc_delta_inr"]
        if ad >= 0:
            ad_str = f"+{fmt_lakh(ad)}"
        else:
            ad_str = f"-{fmt_lakh(-ad)}"
        fno = "Y" if r.get("fno_eligible") else "N"
        lines.append(
            f"| {r['geo_rank']} | {r['pre_rank']} | {arrow} | `{r['ticker']}` "
            f"| {sector} | {r['adj_score']:.1f} | {r['geo_delta']:+d} "
            f"| {r['adj_score_geo']:.1f} | {fmt_lakh(r['alloc_inr'])} "
            f"| {ad_str} | {fno} |"
        )

    lines += [
        "",
        "## Top movers UP (geo overlay added the most rank)",
        "",
        "| New # | Old # | Δ | Ticker | Bucket | Geo Δ | New Alloc | Rationale |",
        "|---:|---:|:---:|---|---|---:|---:|---|",
    ]
    for r in movers_up:
        lines.append(
            f"| {r['geo_rank']} | {r['pre_rank']} | ↑{r['rank_delta']} "
            f"| `{r['ticker']}` | {r['geo_bucket']} | {r['geo_delta']:+d} "
            f"| {fmt_lakh(r['alloc_inr'])} | {r['geo_rationale']} |"
        )

    lines += [
        "",
        "## Top movers DOWN",
        "",
        "| New # | Old # | Δ | Ticker | Bucket | Geo Δ | New Alloc | Rationale |",
        "|---:|---:|:---:|---|---|---:|---:|---|",
    ]
    for r in movers_down:
        lines.append(
            f"| {r['geo_rank']} | {r['pre_rank']} | ↓{-r['rank_delta']} "
            f"| `{r['ticker']}` | {r['geo_bucket']} | {r['geo_delta']:+d} "
            f"| {fmt_lakh(r['alloc_inr'])} | {r['geo_rationale']} |"
        )

    # Sector mix
    sector_alloc: dict[str, list] = {}
    for r in buys_post:
        s = r.get("sector") or "Other"
        sector_alloc.setdefault(s, [0, 0.0, 0.0])
        sector_alloc[s][0] += 1
        sector_alloc[s][1] += r["alloc_inr"]
        sector_alloc[s][2] += r["pre_alloc_inr"]
    sec_sorted = sorted(sector_alloc.items(), key=lambda kv: kv[1][1], reverse=True)
    lines += [
        "",
        "## Sector-mix shift (post overlay vs pre overlay)",
        "",
        "| Sector | # | Pre Alloc | Post Alloc | Δ |",
        "|---|---:|---:|---:|---:|",
    ]
    for s, (n, post, pre) in sec_sorted:
        delta = post - pre
        sign = "+" if delta >= 0 else "-"
        lines.append(f"| {s} | {n} | {fmt_lakh(pre)} | {fmt_lakh(post)} "
                     f"| {sign}{fmt_lakh(abs(delta))} |")

    lines += [
        "",
        "## Notes",
        "",
        "- This is research, **not** financial advice.",
        "- The geo-delta is a **discretionary judgement overlay** of size ±6 max, "
        "applied on top of the data-driven Base + Doc-evidence stack. It is meant "
        "to encode: 'how does the May 2026 macro regime tilt our conviction?'",
        "- Re-run with a different `GEO_BUCKETS` mapping if the macro regime shifts "
        "(e.g. Iran ceasefire -> drop OMC penalty, drop defence premium).",
        "- The per-stock thesis files in `analyses_topmcap/` are unchanged - they "
        "remain the ground truth for fundamentals.",
    ]
    Path(args.out_md).write_text("\n".join(lines), encoding="utf-8")
    print(f"  wrote {args.out_md}")
    print(f"\n[H] DONE  movers up: {len(movers_up)}  movers down: {len(movers_down)}  "
          f"top up: {movers_up[0]['ticker']} +{movers_up[0]['rank_delta']}  "
          f"top down: {movers_down[0]['ticker']} {movers_down[0]['rank_delta']}")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
