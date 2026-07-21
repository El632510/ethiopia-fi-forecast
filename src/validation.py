"""Validate the unified dataset before running any analysis on it."""

from typing import List

import pandas as pd

from src import config

REQUIRED_COLUMNS = [
    "record_id", "record_type", "category", "pillar", "indicator",
    "indicator_code", "value_numeric", "observation_date", "source_name",
    "source_type", "confidence",
]


def check_required_columns(df: pd.DataFrame) -> List[str]:
    """Return a list of required columns that are missing from the dataframe."""
    return [col for col in REQUIRED_COLUMNS if col not in df.columns]


def check_duplicate_record_ids(df: pd.DataFrame) -> pd.Series:
    """Return record_ids that appear more than once."""
    counts = df["record_id"].value_counts()
    return counts[counts > 1]


def check_valid_pillars(df: pd.DataFrame) -> pd.DataFrame:
    """Return rows where pillar is filled in but not one of the valid codes."""
    has_pillar = df["pillar"].notna()
    invalid = ~df["pillar"].isin(config.VALID_PILLARS)
    return df[has_pillar & invalid]


def check_valid_confidence(df: pd.DataFrame) -> pd.DataFrame:
    """Return rows where confidence is not one of the valid levels."""
    invalid = ~df["confidence"].isin(config.VALID_CONFIDENCE_LEVELS)
    return df[invalid]


def check_valid_record_types(df: pd.DataFrame) -> pd.DataFrame:
    """Return rows where record_type is not one of the valid types."""
    invalid = ~df["record_type"].isin(config.VALID_RECORD_TYPES)
    return df[invalid]


def check_missing_values(df: pd.DataFrame, columns: List[str]) -> pd.Series:
    """Count missing values for the given columns."""
    return df[columns].isna().sum()


def run_validation_summary(main_df: pd.DataFrame, impact_df: pd.DataFrame) -> None:
    """Print a quick validation summary for both sheets. Used in the notebook."""
    missing_cols = check_required_columns(main_df)
    print("Missing required columns:", missing_cols if missing_cols else "none")

    dupes = check_duplicate_record_ids(main_df)
    print(f"Duplicate record_ids in main sheet: {len(dupes)}")

    bad_pillars = check_valid_pillars(main_df)
    print(f"Rows with invalid pillar values: {len(bad_pillars)}")

    bad_confidence = check_valid_confidence(main_df)
    print(f"Rows with invalid confidence values: {len(bad_confidence)}")

    bad_types = check_valid_record_types(main_df)
    print(f"Rows with invalid record_type values: {len(bad_types)}")

    total_records = len(main_df) + len(impact_df)
    print(f"Total records (main + impact_link): {total_records}")
