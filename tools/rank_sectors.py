"""
Step 6 of the sector-driven basket pipeline.

Aggregates per-fine-sector composite scores across the full top-500 universe,
multiplies by the geo-multiplier from data/regime_card_202605.json, and
ranks sectors to pick the TOP 7.

Inputs:
  --ranked        e.g., data/top500_ranked.json
  --regime        e.g., data/regime_card_202605.json
  --out-md        e.g., sector_rank_202605.md
  --out-json      e.g., data/sector_rank_202605.json
  --guaranteed    optional list of sectors that must appear in top-N
                  (e.g., 'Pharma - Generics (US),Hospitals / Diagnostics')

Fine-sector resolution:
  Screener's `industry` field is coarse (~18 buckets like "Healthcare").
  We sub-classify by ticker using FINE_OVERRIDES (e.g., SUNPHARMA -> Pharma -
  Generics (US)).  Anything not in the override map falls back to the coarse
  mapping in COARSE_TO_FINE.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DATA_DIR = REPO / "data"

# Coarse industry → default fine sector (used when no FINE_OVERRIDES match)
COARSE_TO_FINE: dict[str, str] = {
    "Financial Services": "Private Banks",          # default; overridden per ticker
    "Healthcare": "Pharma - Generics (US)",        # default; overridden per ticker
    "Capital Goods": "Capital Goods",
    "Automobile and Auto Components": "Auto - Passenger 4W",
    "Information Technology": "IT Services - Tier 1 (TCS/Infy)",
    "Fast Moving Consumer Goods": "FMCG - Urban",
    "Power": "Power - Generation (Thermal/Hydro)",
    "Oil, Gas & Consumable Fuels": "Oil & Gas - Upstream",
    "Oil Gas & Consumable Fuels": "Oil & Gas - Upstream",
    "Metals & Mining": "Metals - Mining",
    "Consumer Durables": "Consumer Durables / Appliances",
    "Consumer Services": "Hotels / Tourism",
    "Chemicals": "Speciality Chemicals",
    "Services": "Logistics - Land/Express",
    "Construction Materials": "Cement",
    "Realty": "Real Estate",
    "Telecommunication": "Telecom",
    "Construction": "Infrastructure / EPC",
    "Diversified": "Diversified Conglomerates",
    "Textiles": "Textiles - Cotton/Apparel",
    "Media Entertainment & Publication": "Media / Entertainment",
    "Forest Materials": "Diversified Conglomerates",
}

# Ticker-level fine-sub-sector overrides.  Authoritative for sectors where
# screener's "Sector"/"Industry" is too coarse (pharma, hospitals, NBFC, etc.)
FINE_OVERRIDES: dict[str, str] = {
    # ----- HEALTHCARE split -----
    # Pharma - Generics (US-skewed)
    "SUNPHARMA": "Pharma - Generics (US)",
    "CIPLA": "Pharma - Generics (US)",
    "LUPIN": "Pharma - Generics (US)",
    "DRREDDY": "Pharma - Generics (US)",
    "AUROPHARMA": "Pharma - Generics (US)",
    "ZYDUSLIFE": "Pharma - Generics (US)",
    "TORNTPHARM": "Pharma - Generics (US)",
    "BIOCON": "Pharma - Generics (US)",
    "GLAND": "Pharma - Generics (US)",
    "NATCOPHARM": "Pharma - Generics (US)",
    "GRANULES": "Pharma - Generics (US)",
    "AJANTPHARM": "Pharma - Domestic",
    "IPCALAB": "Pharma - Domestic",
    "ALKEM": "Pharma - Domestic",
    "GLENMARK": "Pharma - Domestic",
    "MANKIND": "Pharma - Domestic",
    "ERIS": "Pharma - Domestic",
    "JBCHEMPHARM": "Pharma - Domestic",
    "JBCHEPHARM": "Pharma - Domestic",
    "ABBOTINDIA": "Pharma - Domestic",
    "PFIZER": "Pharma - Domestic",
    "SANOFI": "Pharma - Domestic",
    "GSKPHARMA": "Pharma - Domestic",
    "PROCTER": "Pharma - Domestic",
    "DIVISLAB": "Pharma - CDMO/CRO",
    "DIVIS": "Pharma - CDMO/CRO",
    "SUVENPHAR": "Pharma - CDMO/CRO",
    "LAURUSLABS": "Pharma - CDMO/CRO",
    "SYNGENE": "Pharma - CDMO/CRO",
    "PIRAMALPHARM": "Pharma - CDMO/CRO",
    "PPLPHARMA": "Pharma - CDMO/CRO",
    "NEULANDLAB": "Pharma - CDMO/CRO",
    "JUBLPHARMA": "Pharma - CDMO/CRO",
    # Hospitals
    "APOLLOHOSP": "Hospitals / Diagnostics",
    "MAXHEALTH": "Hospitals / Diagnostics",
    "FORTIS": "Hospitals / Diagnostics",
    "NH": "Hospitals / Diagnostics",
    "NARAYANA": "Hospitals / Diagnostics",
    "KIMS": "Hospitals / Diagnostics",
    "RAINBOW": "Hospitals / Diagnostics",
    "ASTERDM": "Hospitals / Diagnostics",
    "JUPITER": "Hospitals / Diagnostics",
    "YATHARTH": "Hospitals / Diagnostics",
    "GLOBALHLTH": "Hospitals / Diagnostics",
    "MEDANTA": "Hospitals / Diagnostics",
    "MEDPLUS": "Hospitals / Diagnostics",
    "POLYMED": "Hospitals / Diagnostics",
    "POLYMEDICURE": "Hospitals / Diagnostics",
    "KRSNAA": "Hospitals / Diagnostics",
    "METROPOLIS": "Hospitals / Diagnostics",
    "DRLAL": "Hospitals / Diagnostics",
    "VIJAYA": "Hospitals / Diagnostics",
    "THYROCARE": "Hospitals / Diagnostics",
    # ----- FINANCIAL SERVICES split -----
    # Private Banks
    "HDFCBANK": "Private Banks", "ICICIBANK": "Private Banks",
    "AXISBANK": "Private Banks", "KOTAKBANK": "Private Banks",
    "INDUSINDBK": "Private Banks", "FEDERALBNK": "Private Banks",
    "IDFCFIRSTB": "Private Banks", "BANDHANBNK": "Private Banks",
    "RBLBANK": "Private Banks", "YESBANK": "Private Banks",
    "CSBBANK": "Private Banks", "DCBBANK": "Private Banks",
    "KARURVYSYA": "Private Banks", "CUB": "Private Banks",
    "TMBL": "Private Banks", "SOUTHBANK": "Private Banks",
    # PSU Banks
    "SBIN": "PSU Banks", "BANKBARODA": "PSU Banks", "PNB": "PSU Banks",
    "CANBK": "PSU Banks", "UNIONBANK": "PSU Banks", "INDIANB": "PSU Banks",
    "IOB": "PSU Banks", "CENTRALBK": "PSU Banks", "MAHABANK": "PSU Banks",
    "BANKINDIA": "PSU Banks", "UCOBANK": "PSU Banks", "PSB": "PSU Banks",
    # NBFC - Housing/Vehicle
    "BAJFINANCE": "NBFC - Housing / Vehicle",
    "BAJAJHLDNG": "Diversified Conglomerates",
    "BAJAJFINSV": "NBFC - Housing / Vehicle",
    "BAJAJHFL": "NBFC - Housing / Vehicle",
    "CHOLAFIN": "NBFC - Housing / Vehicle",
    "M&MFIN": "NBFC - Housing / Vehicle",
    "SHRIRAMFIN": "NBFC - Housing / Vehicle",
    "LICHSGFIN": "NBFC - Housing / Vehicle",
    "PNBHOUSING": "NBFC - Housing / Vehicle",
    "CANFINHOME": "NBFC - Housing / Vehicle",
    "HUDCO": "NBFC - Housing / Vehicle",
    "POONAWALLA": "NBFC - Housing / Vehicle",
    "MUTHOOTFIN": "NBFC - Housing / Vehicle",
    "MANAPPURAM": "NBFC - Housing / Vehicle",
    "SUNDARMFIN": "NBFC - Housing / Vehicle",
    "PFC": "NBFC - Housing / Vehicle",
    "RECLTD": "NBFC - Housing / Vehicle",
    "IRFC": "NBFC - Housing / Vehicle",
    # MFI
    "CREDITACC": "NBFC - Microfinance / Small",
    "FUSION": "NBFC - Microfinance / Small",
    "SPANDANA": "NBFC - Microfinance / Small",
    "UJJIVANSFB": "NBFC - Microfinance / Small",
    "EQUITASBNK": "NBFC - Microfinance / Small",
    "AUBANK": "NBFC - Microfinance / Small",
    "AAVAS": "NBFC - Microfinance / Small",
    # Life insurance
    "SBILIFE": "Life Insurance", "HDFCLIFE": "Life Insurance",
    "LICI": "Life Insurance", "MAXFIN": "Life Insurance",
    "IPRULIFE": "Life Insurance", "ICICIPRULI": "Life Insurance",
    # General insurance
    "ICICIGI": "General Insurance", "GICRE": "General Insurance",
    "STARHEALTH": "General Insurance", "NIACL": "General Insurance",
    # AMC / capital markets
    "HDFCAMC": "AMC / Capital Markets",
    "NIPPON": "AMC / Capital Markets",
    "NAM-INDIA": "AMC / Capital Markets",
    "UTIAMC": "AMC / Capital Markets",
    "ABSLAMC": "AMC / Capital Markets",
    "ANGELONE": "AMC / Capital Markets",
    "MOTILALOFS": "AMC / Capital Markets",
    "360ONE": "AMC / Capital Markets",
    # Exchanges
    "BSE": "Exchanges / Depositories",
    "MCX": "Exchanges / Depositories",
    "CDSL": "Exchanges / Depositories",
    "IEX": "Exchanges / Depositories",
    "CAMS": "Exchanges / Depositories",
    "KFINTECH": "Exchanges / Depositories",
    # ----- POWER split -----
    "NTPC": "Power - Generation (Thermal/Hydro)",
    "NTPCGREEN": "Power - Renewables / Solar",
    "TATAPOWER": "Power - Generation (Thermal/Hydro)",
    "ADANIPOWER": "Power - Generation (Thermal/Hydro)",
    "JSWENERGY": "Power - Generation (Thermal/Hydro)",
    "POWERGRID": "Power - Transmission",
    "ADANIENSOL": "Power - Transmission",
    "ADANIGREEN": "Power - Renewables / Solar",
    "WAAREEENER": "Renewable Manufacturing (Solar Mod/Cell)",
    "PREMIERENE": "Renewable Manufacturing (Solar Mod/Cell)",
    "WEBSOL": "Renewable Manufacturing (Solar Mod/Cell)",
    "SUZLON": "Power Equipment",
    "INOXWIND": "Power Equipment",
    "BHEL": "Power Equipment",
    "TRIVENI": "Power Equipment",
    "TRITURBINE": "Power Equipment",
    "SIEMENS": "Power Equipment",
    "ABB": "Power Equipment",
    "CGPOWER": "Power Equipment",
    "CUMMINSIND": "Power Equipment",
    "KIRLOSBROS": "Power Equipment",
    "HBLENGINE": "Power Equipment",
    # ----- OIL & GAS split -----
    "ONGC": "Oil & Gas - Upstream",
    "OIL": "Oil & Gas - Upstream",
    "BPCL": "Oil & Gas - OMC",
    "HPCL": "Oil & Gas - OMC",
    "HINDPETRO": "Oil & Gas - OMC",
    "IOC": "Oil & Gas - OMC",
    "IOCL": "Oil & Gas - OMC",
    "MRPL": "Oil & Gas - OMC",
    "CHENNPETRO": "Oil & Gas - OMC",
    "GAIL": "Oil & Gas - Gas Utility / CGD",
    "GUJGASLTD": "Oil & Gas - Gas Utility / CGD",
    "GSPL": "Oil & Gas - Gas Utility / CGD",
    "IGL": "Oil & Gas - Gas Utility / CGD",
    "MGL": "Oil & Gas - Gas Utility / CGD",
    "PETRONET": "Oil & Gas - Gas Utility / CGD",
    "ATGL": "Oil & Gas - Gas Utility / CGD",
    "AEGISLOG": "Oil & Gas - Gas Utility / CGD",
    "AEGISVOPAK": "Logistics - Shipping/Ports",
    "CASTROLIND": "Oil & Gas - OMC",
    # ----- METALS split -----
    "TATASTEEL": "Metals - Steel", "JSWSTEEL": "Metals - Steel",
    "SAIL": "Metals - Steel", "JINDALSTEL": "Metals - Steel",
    "JSPL": "Metals - Steel", "JSL": "Metals - Steel",
    "RATNAMANI": "Metals - Steel", "APLAPOLLO": "Metals - Steel",
    "WELCORP": "Metals - Steel", "JTLIND": "Metals - Steel",
    "HINDALCO": "Metals - Non-Ferrous (Al/Cu/Zn)",
    "VEDL": "Metals - Non-Ferrous (Al/Cu/Zn)",
    "HINDZINC": "Metals - Non-Ferrous (Al/Cu/Zn)",
    "NALCO": "Metals - Non-Ferrous (Al/Cu/Zn)",
    "NMDC": "Metals - Mining",
    "COALINDIA": "Metals - Mining",
    "MOIL": "Metals - Mining",
    "GMDCLTD": "Metals - Mining",
    # ----- DEFENCE -----
    "HAL": "Defence", "BEL": "Defence", "BEML": "Defence",
    "BDL": "Defence", "MAZDOCK": "Defence", "COCHINSHIP": "Defence",
    "GRSE": "Defence", "DATAPATTNS": "Defence", "MTARTECH": "Defence",
    "PARAS": "Defence", "ASTRAMICRO": "Defence", "IDEAFORGE": "Defence",
    "ZENTEC": "Defence", "SOLARINDS": "Defence", "PREMIEREXP": "Defence",
    "BHARATFORG": "Auto Ancillaries",   # also defence but auto dominant
    "MIDHANI": "Defence",
    # ----- RAILWAYS / CAP GOODS / EPC -----
    "TITAGARH": "Railways - Wagons/Coaches",
    "TEXRAIL": "Railways - Wagons/Coaches",
    "JWL": "Railways - Wagons/Coaches",
    "RVNL": "Railways - Wagons/Coaches",
    "IRCON": "Railways - Wagons/Coaches",
    "RAILTEL": "Railways - Wagons/Coaches",
    "CONCOR": "Logistics - Land/Express",
    "DELHIVERY": "Logistics - Land/Express",
    "TCIEXP": "Logistics - Land/Express",
    "MAHLOG": "Logistics - Land/Express",
    "BLUEDART": "Logistics - Land/Express",
    "VRLLOG": "Logistics - Land/Express",
    "ADANIPORTS": "Logistics - Shipping/Ports",
    "JSWINFRA": "Logistics - Shipping/Ports",
    "GPPL": "Logistics - Shipping/Ports",
    "MAHSEAMLES": "Logistics - Shipping/Ports",
    "SCI": "Logistics - Shipping/Ports",
    "GESHIP": "Logistics - Shipping/Ports",
    "LT": "Infrastructure / EPC", "KEC": "Infrastructure / EPC",
    "KALPATPOWR": "Infrastructure / EPC",
    "NCC": "Infrastructure / EPC", "IRB": "Infrastructure / EPC",
    "PNCINFRA": "Infrastructure / EPC", "KNRCON": "Infrastructure / EPC",
    "HGINFRA": "Infrastructure / EPC", "GMR": "Infrastructure / EPC",
    "GMRINFRA": "Infrastructure / EPC",
    "GMRAIRPORT": "Infrastructure / EPC",
    # ----- AUTO split -----
    "MARUTI": "Auto - Passenger 4W", "M&M": "Auto - Passenger 4W",
    "MAHINDCIE": "Auto Ancillaries",
    "TATAMOTORS": "Auto - Passenger 4W",
    "EICHERMOT": "Auto - 2W (ICE)",   # Royal Enfield-dominant
    "HEROMOTOCO": "Auto - 2W (ICE)",
    "BAJAJ-AUTO": "Auto - 2W (ICE)",
    "TVSMOTOR": "Auto - 2W (ICE)",
    "OLAELEC": "Auto - EV pure-play",
    "ATHERIND": "Auto - EV pure-play",
    "ASHOKLEY": "Auto - CV / Tractors",
    "ESCORTS": "Auto - CV / Tractors",
    "VSTTILLERS": "Auto - CV / Tractors",
    "SONACOMS": "Auto Ancillaries",
    "MOTHERSON": "Auto Ancillaries",
    "ENDURANCE": "Auto Ancillaries",
    "EXIDEIND": "Auto Ancillaries",
    "AMARAJABAT": "Auto Ancillaries",
    "SCHAEFFLER": "Auto Ancillaries",
    "BOSCHLTD": "Auto Ancillaries",
    "MRF": "Auto Ancillaries", "APOLLOTYRE": "Auto Ancillaries",
    "JKTYRE": "Auto Ancillaries", "BALKRISIND": "Auto Ancillaries",
    "CEATLTD": "Auto Ancillaries", "TIINDIA": "Auto Ancillaries",
    "BHARAT": "Auto Ancillaries",
    "SAMHI": "Hotels / Tourism",
    # ----- FMCG split -----
    "ITC": "FMCG - Rural Skew",
    "BRITANNIA": "FMCG - Rural Skew",
    "DABUR": "FMCG - Rural Skew",
    "EMAMI": "FMCG - Rural Skew",
    "BAJAJCON": "FMCG - Rural Skew",
    "MARICO": "FMCG - Rural Skew",
    "GODREJCP": "FMCG - Urban",
    "HINDUNILVR": "FMCG - Urban",
    "NESTLEIND": "FMCG - Urban",
    "COLPAL": "FMCG - Urban",
    "TATACONSUM": "FMCG - Urban",
    "VBL": "FMCG - Urban",
    "RADICO": "FMCG - Urban",
    "UNITDSPR": "FMCG - Urban",
    "UNITED": "FMCG - Urban",
    "MCDOWELL-N": "FMCG - Urban",
    # ----- IT split (no need to subclass for negative regime) -----
    # ----- MEDIA -----
    "PVRINOX": "Media / Entertainment",
    "ZEEL": "Media / Entertainment",
    "SUNTV": "Media / Entertainment",
    "DISHTV": "Media / Entertainment",
    "TIPSINDLTD": "Media / Entertainment",
    "SAREGAMA": "Media / Entertainment",
    # ----- REAL ESTATE -----
    "DLF": "Real Estate", "OBEROIRLTY": "Real Estate",
    "PRESTIGE": "Real Estate", "BRIGADE": "Real Estate",
    "GODREJPROP": "Real Estate", "MACROTECH": "Real Estate",
    "LODHA": "Real Estate", "PHOENIXLTD": "Real Estate",
    "SOBHA": "Real Estate", "MAHLIFE": "Real Estate",
    # ----- HOTELS -----
    "INDHOTEL": "Hotels / Tourism", "CHALET": "Hotels / Tourism",
    "EIHOTEL": "Hotels / Tourism", "LEMONTREE": "Hotels / Tourism",
    "MAHINDHOLI": "Hotels / Tourism",
    # ----- TELECOM -----
    "BHARTIARTL": "Telecom", "VIINDUS": "Telecom", "TATACOMM": "Telecom",
    "RCOM": "Telecom", "INDUSTOWER": "Telecom",
    "TEJASNET": "Telecom", "HFCL": "Telecom",
    # ----- CONSUMER DURABLES -----
    "TITAN": "Retail - Jewellery", "KALYANKJIL": "Retail - Jewellery",
    "SENCO": "Retail - Jewellery", "PCJEWELLER": "Retail - Jewellery",
    "DPABHUSHAN": "Retail - Jewellery",
    "HAVELLS": "Consumer Durables / Appliances",
    "VOLTAS": "Consumer Durables / Appliances",
    "CROMPTON": "Consumer Durables / Appliances",
    "SYMPHONY": "Consumer Durables / Appliances",
    "WHIRLPOOL": "Consumer Durables / Appliances",
    "DIXON": "Consumer Durables / Appliances",
    "AMBER": "Consumer Durables / Appliances",
    "POLYCAB": "Consumer Durables / Appliances",
    "KEI": "Consumer Durables / Appliances",
    "FINCABLES": "Consumer Durables / Appliances",
    "BLUESTARCO": "Consumer Durables / Appliances",
    "ORIENTELEC": "Consumer Durables / Appliances",
    "TRENT": "Retail - Apparel/Lifestyle",
    "VMART": "Retail - Apparel/Lifestyle",
    "ABFRL": "Retail - Apparel/Lifestyle",
    "PAGEIND": "Retail - Apparel/Lifestyle",
    "JUBLFOOD": "QSR / Restaurants",
    "WESTLIFE": "QSR / Restaurants",
    "SAPPHIRE": "QSR / Restaurants",
    "DEVYANI": "QSR / Restaurants",
    "BARBEQUE": "QSR / Restaurants",
    # ----- CEMENT / BUILDING MATS -----
    "ULTRACEMCO": "Cement", "ACC": "Cement", "AMBUJACEM": "Cement",
    "SHREECEM": "Cement", "DALBHARAT": "Cement", "JKCEMENT": "Cement",
    "RAMCOCEM": "Cement", "INDIACEM": "Cement",
    "BIRLACORPN": "Cement", "HEIDELBERG": "Cement", "NUVOCO": "Cement",
    "STARCEMENT": "Cement", "ORIENTCEM": "Cement",
    "ASTRAL": "Building Materials (tiles/pipes)",
    "SUPREMEIND": "Building Materials (tiles/pipes)",
    "FINOLEXIND": "Building Materials (tiles/pipes)",
    "KAJARIACER": "Building Materials (tiles/pipes)",
    "CERA": "Building Materials (tiles/pipes)",
    "SOMANYCERA": "Building Materials (tiles/pipes)",
    "PRINCEPIPE": "Building Materials (tiles/pipes)",
    "PIDILITIND": "Building Materials (tiles/pipes)",
    "RATNAMNI": "Building Materials (tiles/pipes)",
    # ----- CHEMICALS -----
    "SRF": "Speciality Chemicals", "AARTI": "Speciality Chemicals",
    "AARTIIND": "Speciality Chemicals",
    "NAVINFLUOR": "Speciality Chemicals",
    "PIIND": "Speciality Chemicals",
    "VINATIORGA": "Speciality Chemicals",
    "DEEPAKNTR": "Speciality Chemicals",
    "GUJALKALI": "Speciality Chemicals",
    "FINPIPE": "Speciality Chemicals",
    "GHCL": "Speciality Chemicals",
    "TATACHEM": "Speciality Chemicals",
    "ALKYLAMINE": "Speciality Chemicals",
    "BALAMINES": "Speciality Chemicals",
    "ANURAS": "Speciality Chemicals",
    "ASTEC": "Agrochem / Fertilisers",
    "UPL": "Agrochem / Fertilisers",
    "BAYERCROP": "Agrochem / Fertilisers",
    "RALLIS": "Agrochem / Fertilisers",
    "DHANUKA": "Agrochem / Fertilisers",
    "SUMICHEM": "Agrochem / Fertilisers",
    "CORROMANDEL": "Agrochem / Fertilisers",
    "COROMANDEL": "Agrochem / Fertilisers",
    "GNFC": "Agrochem / Fertilisers",
    "RCF": "Agrochem / Fertilisers",
    "GSFC": "Agrochem / Fertilisers",
    "MADRASFERT": "Agrochem / Fertilisers",
    "CHAMBLFERT": "Agrochem / Fertilisers",
    "FACT": "Agrochem / Fertilisers",
    "BAJAJHIND": "Sugar / Agri-processing",
    "EIDPARRY": "Sugar / Agri-processing",
    "DHAMPUR": "Sugar / Agri-processing",
    "DCMSHRIRAM": "Sugar / Agri-processing",
    "RENUKA": "Sugar / Agri-processing",
    "BALRAMCHIN": "Sugar / Agri-processing",
    # ----- PAINTS -----
    "ASIANPAINT": "Paints", "BERGEPAINT": "Paints",
    "KANSAINER": "Paints", "INDIGOPNTS": "Paints",
    "AKZOINDIA": "Paints", "SHALPAINTS": "Paints",
    # ----- DIVERSIFIED CONGLOMERATES -----
    "RELIANCE": "Diversified Conglomerates",
    "ITC": "FMCG - Rural Skew",   # ITC is FMCG-dominant
    "GRASIM": "Diversified Conglomerates",
    "TATAINVEST": "Diversified Conglomerates",
    "ADANIENT": "Diversified Conglomerates",
    "VEDL": "Metals - Non-Ferrous (Al/Cu/Zn)",
    "PIRAMALENT": "Diversified Conglomerates",
    "JSW HOLDING": "Diversified Conglomerates",
    "PILANIINVS": "Diversified Conglomerates",
}


def load_regime_multipliers(regime_path: Path) -> dict[str, dict]:
    """Returns sector_name -> {multiplier, tag, thesis}."""
    regime = json.loads(regime_path.read_text(encoding="utf-8"))
    out: dict[str, dict] = {}
    for s in regime["sectors"]:
        out[s["sector"]] = {
            "multiplier": s["multiplier"],
            "tag": s["tag"],
            "thesis": s["thesis"],
        }
    return out


def fine_sector_for(ticker: str, coarse: str) -> str:
    if ticker in FINE_OVERRIDES:
        return FINE_OVERRIDES[ticker]
    return COARSE_TO_FINE.get(coarse, "Diversified Conglomerates")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ranked", required=True,
                    help="Quick-score JSON (output of tools.score_universe).")
    ap.add_argument("--regime", default="data/regime_card_202605.json")
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--top-n", type=int, default=7)
    ap.add_argument("--guaranteed", default="",
                    help="Comma-sep list of fine-sectors that MUST be in top-N.")
    ap.add_argument("--min-stocks", type=int, default=3,
                    help="Minimum #stocks in sector to be eligible "
                         "(prevents single-stock sectors winning).")
    args = ap.parse_args()

    regime = load_regime_multipliers(Path(args.regime))
    ranked = json.loads(Path(args.ranked).read_text(encoding="utf-8"))
    guaranteed = [s.strip() for s in args.guaranteed.split(",") if s.strip()]

    # Aggregate per fine-sector
    buckets: dict[str, list[dict]] = {}
    for r in ranked:
        coarse = r.get("sector") or r.get("industry") or "Diversified"
        fine = fine_sector_for(r["ticker"], coarse)
        buckets.setdefault(fine, []).append(r)

    # Compute sector composites
    out_sectors = []
    for fine, stocks in buckets.items():
        scores = [s.get("composite_score") or s.get("score") or 0
                  for s in stocks]
        scores_valid = [s for s in scores if s > 0]
        if not scores_valid:
            continue
        n = len(scores_valid)
        if n < args.min_stocks and fine not in guaranteed:
            continue
        median = statistics.median(scores_valid)
        top_q = sorted(scores_valid, reverse=True)[: max(1, n // 4)]
        top_q_avg = sum(top_q) / len(top_q)
        n_above_70 = sum(1 for s in scores_valid if s >= 70)
        fno_n = sum(1 for s in stocks if s.get("fno_eligible"))
        reg = regime.get(fine, {"multiplier": 1.00,
                                "tag": "NEUTRAL",
                                "thesis": "Not in regime card; default neutral."})
        mult = reg["multiplier"]
        # Sector composite = top-quartile-avg × multiplier + 0.5 × median × multiplier
        sector_composite = round(top_q_avg * mult + 0.3 * median * mult, 2)
        out_sectors.append({
            "fine_sector": fine,
            "n_stocks": n,
            "n_above_70": n_above_70,
            "fno_n": fno_n,
            "median_score": round(median, 2),
            "top_quartile_avg": round(top_q_avg, 2),
            "geo_multiplier": mult,
            "geo_tag": reg["tag"],
            "sector_composite": sector_composite,
            "thesis": reg["thesis"],
            "top_5_tickers": [s["ticker"]
                              for s in sorted(stocks,
                                              key=lambda x: x.get("composite_score") or
                                                            x.get("score") or 0,
                                              reverse=True)[:5]],
            "guaranteed": fine in guaranteed,
        })
    out_sectors.sort(key=lambda x: x["sector_composite"], reverse=True)

    # Pick top-N with guaranteed sectors injected if missing
    picked = []
    picked_names: set[str] = set()
    for s in out_sectors:
        if len(picked) >= args.top_n:
            break
        picked.append(s)
        picked_names.add(s["fine_sector"])
    # Inject guaranteed sectors
    for g in guaranteed:
        if g in picked_names:
            continue
        match = next((s for s in out_sectors if s["fine_sector"] == g), None)
        if not match:
            print(f"[WARN] guaranteed sector '{g}' has no qualifying stocks")
            continue
        # Displace the lowest-composite non-guaranteed pick
        non_g_sorted = sorted([p for p in picked if not p.get("guaranteed")],
                              key=lambda x: x["sector_composite"])
        if non_g_sorted:
            drop = non_g_sorted[0]
            picked = [p for p in picked if p["fine_sector"] != drop["fine_sector"]]
        picked.append(match)
        picked_names.add(g)
    picked.sort(key=lambda x: x["sector_composite"], reverse=True)

    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(
        json.dumps({"top_n": args.top_n, "guaranteed": guaranteed,
                    "picked": picked, "all": out_sectors}, indent=2),
        encoding="utf-8",
    )

    # MD report
    md = []
    md.append(f"# Sector Ranking — 23 May 2026\n")
    md.append(f"Source: `{args.ranked}` × `{args.regime}`\n")
    md.append(f"Top-N picked: **{args.top_n}**  •  Guaranteed: "
              f"{', '.join(guaranteed) if guaranteed else '(none)'}\n")
    md.append("\n## TOP-7 SECTORS (winners of the May-2026 regime)\n")
    md.append("| # | Fine sector | Tag | Geo× | Median score | Top-Q avg | "
              "Sector composite | Top tickers | Guaranteed |")
    md.append("|---:|---|---|---:|---:|---:|---:|---|:---:|")
    for i, s in enumerate(picked, 1):
        md.append(
            f"| {i} | **{s['fine_sector']}** | {s['geo_tag']} | "
            f"{s['geo_multiplier']:.2f} | {s['median_score']:.1f} | "
            f"{s['top_quartile_avg']:.1f} | **{s['sector_composite']:.1f}** | "
            f"{', '.join(s['top_5_tickers'][:5])} | "
            f"{'★' if s.get('guaranteed') else ''} |"
        )
    md.append("\n### Per-sector thesis\n")
    for i, s in enumerate(picked, 1):
        md.append(f"#### {i}. {s['fine_sector']}\n")
        md.append(f"> {s['thesis']}\n")
        md.append(f"- N stocks in top-500: {s['n_stocks']} (F&O: {s['fno_n']}, "
                  f"score>=70: {s['n_above_70']})")
        md.append(f"- Top-5 candidates: `{', '.join(s['top_5_tickers'])}`\n")

    md.append("\n## All sectors (sorted by composite)\n")
    md.append("| # | Fine sector | Tag | Geo× | N | F&O | Median | Top-Q | "
              "Sector composite |")
    md.append("|---:|---|---|---:|---:|---:|---:|---:|---:|")
    for i, s in enumerate(out_sectors, 1):
        md.append(
            f"| {i} | {s['fine_sector']} | {s['geo_tag']} | "
            f"{s['geo_multiplier']:.2f} | {s['n_stocks']} | {s['fno_n']} | "
            f"{s['median_score']:.1f} | {s['top_quartile_avg']:.1f} | "
            f"{s['sector_composite']:.1f} |"
        )
    md.append("\n*Research, not financial advice.*\n")

    Path(args.out_md).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_md).write_text("\n".join(md), encoding="utf-8")

    print(f"[6] Picked TOP {len(picked)} sectors:")
    for s in picked:
        flag = " (guaranteed)" if s.get("guaranteed") else ""
        print(f"  - {s['fine_sector']:<40s} composite={s['sector_composite']:>6.1f}"
              f"  geo={s['geo_multiplier']:.2f}  n={s['n_stocks']}{flag}")
    print(f"[6] Wrote {args.out_md} and {args.out_json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
