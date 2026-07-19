"""Load the raw Ethiopia financial inclusion data files."""

from typing import Tuple

import pandas as pd

from src import config


def load_main_data() -> pd.DataFrame:
    """Load the main sheet: observation, event, and target records."""
    return pd.read_excel(config.UNIFIED_DATA_FILE, sheet_name=config.MAIN_SHEET_NAME)


def load_impact_links() -> pd.DataFrame:
    """Load the impact_link records from the separate Impact_sheet."""
    return pd.read_excel(config.UNIFIED_DATA_FILE, sheet_name=config.IMPACT_SHEET_NAME)


def load_reference_codes() -> pd.DataFrame:
    """Load the reference_codes table with valid values for each field."""
    return pd.read_excel(config.REFERENCE_CODES_FILE)


def load_all() -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load main data, impact links, and reference codes in one call."""
    main_df = load_main_data()
    impact_df = load_impact_links()
    reference_df = load_reference_codes()
    return main_df, impact_df, reference_df
