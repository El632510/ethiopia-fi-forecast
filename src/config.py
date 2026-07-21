"""
Central configuration for the Ethiopia financial inclusion forecasting project.

Every other module imports paths and reference values from here instead of
hardcoding them. If the reference_codes sheet changes or a file gets renamed,
this is the only file that needs updating.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

UNIFIED_DATA_FILE = RAW_DATA_DIR / "ethiopia_fi_unified_data.xlsx"
REFERENCE_CODES_FILE = RAW_DATA_DIR / "reference_codes.xlsx"

# The unified workbook ships as two sheets: main records (observation/event/
# target) and a separate sheet holding impact_link records.
MAIN_SHEET_NAME = "ethiopia_fi_unified_data"
IMPACT_SHEET_NAME = "Impact_sheet"

# Where Task 1's enriched, validated dataset gets written for reuse by
# Task 2 (EDA), Task 3 (event modeling), and Task 4 (forecasting).
ENRICHED_DATA_FILE = PROCESSED_DATA_DIR / "ethiopia_fi_enriched.csv"
ENRICHED_IMPACT_FILE = PROCESSED_DATA_DIR / "impact_links_enriched.csv"
ENRICHMENT_LOG_FILE = REPORTS_DIR / "data_enrichment_log.md"

# ---------------------------------------------------------------------------
# Reference values (from reference_codes.xlsx)
# ---------------------------------------------------------------------------
# These are the valid values for each categorical field. validation.py checks
# every row against these sets and flags anything that doesn't match.

VALID_RECORD_TYPES = {
    "observation", "event", "impact_link", "target", "baseline", "forecast",
}

VALID_EVENT_CATEGORIES = {
    "product_launch", "market_entry", "market_exit", "policy", "regulation",
    "infrastructure", "partnership", "milestone", "economic", "pricing",
}

VALID_PILLARS = {
    "ACCESS", "USAGE", "QUALITY", "AFFORDABILITY", "TRUST", "DEPTH", "GENDER",
}

VALID_INDICATOR_DIRECTIONS = {"higher_better", "lower_better", "neutral"}

VALID_VALUE_TYPES = {
    "percentage", "count", "currency_etb", "currency_usd", "ratio", "rate",
    "index", "gap_pp", "boolean", "categorical", "text",
}

VALID_SOURCE_TYPES = {
    "survey", "operator", "regulator", "policy", "news", "research",
    "calculated", "field",
}

VALID_CONFIDENCE_LEVELS = {"high", "medium", "low", "estimated"}

VALID_GENDERS = {"all", "male", "female"}

VALID_LOCATIONS = {"national", "urban", "rural"}

VALID_RELATIONSHIP_TYPES = {"direct", "indirect", "enabling", "constraining"}

VALID_IMPACT_DIRECTIONS = {"increase", "decrease", "stabilize", "mixed"}

VALID_IMPACT_MAGNITUDES = {"high", "medium", "low", "negligible"}

VALID_EVIDENCE_BASES = {"empirical", "literature", "theoretical", "expert"}

# ---------------------------------------------------------------------------
# Indicator codes, grouped by pillar
# ---------------------------------------------------------------------------
# These are the indicator_codes already present in the starter dataset.
# Grouped by pillar because Task 3's association matrix (events x indicators)
# and Task 4's forecasting both need to slice indicators by pillar.

INDICATOR_CODES_BY_PILLAR = {
    "ACCESS": [
        "ACC_OWNERSHIP",     # Account Ownership Rate (the primary Access target)
        "ACC_MM_ACCOUNT",    # Mobile Money Account Rate
        "ACC_4G_COV",        # 4G Population Coverage
        "ACC_MOBILE_PEN",    # Mobile Subscription Penetration
        "ACC_FAYDA",         # Fayda Digital ID Enrollment
    ],
    "USAGE": [
        "USG_P2P_COUNT",         # P2P Transaction Count
        "USG_P2P_VALUE",         # P2P Transaction Value
        "USG_ATM_COUNT",         # ATM Transaction Count
        "USG_ATM_VALUE",         # ATM Transaction Value
        "USG_CROSSOVER",         # P2P/ATM Crossover Ratio
        "USG_TELEBIRR_USERS",    # Telebirr Registered Users
        "USG_TELEBIRR_VALUE",    # Telebirr Transaction Value
        "USG_MPESA_USERS",       # M-Pesa Registered Users
        "USG_MPESA_ACTIVE",      # M-Pesa 90-Day Active Users
        "USG_ACTIVE_RATE",       # Mobile Money Activity Rate
        "USG_DIGITAL_PAYMENT",   # Made or received a digital payment (added in Task 1 enrichment)
        "USG_WAGE_ACCOUNT",      # Used account to receive wages (added in Task 1 enrichment)
    ],
    "AFFORDABILITY": [
        "AFF_DATA_INCOME",   # Data Affordability Index
    ],
    "GENDER": [
        "GEN_GAP_ACC",       # Account Ownership Gender Gap
        "GEN_MM_SHARE",      # Female Mobile Money Account Share
        "GEN_GAP_MOBILE",    # Mobile Phone Gender Gap
    ],
}

# Flat lookup, useful when we just need "is this a known code" without
# caring which pillar it belongs to.
ALL_INDICATOR_CODES = {
    code for codes in INDICATOR_CODES_BY_PILLAR.values() for code in codes
}

# The two indicators the whole project is ultimately forecasting (Task 4).
# Called out explicitly here since config is the natural place for both
# "what exists" and "what matters most" to live together.
ACCESS_TARGET_INDICATOR = "ACC_OWNERSHIP"
USAGE_TARGET_INDICATOR = "USG_DIGITAL_PAYMENT"  # matches the brief's Usage definition, added during Task 1 enrichment

# ---------------------------------------------------------------------------
# Misc
# ---------------------------------------------------------------------------
RANDOM_SEED = 42
