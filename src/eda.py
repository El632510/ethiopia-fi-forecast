"""Summary and calculation helpers used in the Task 2 EDA notebook."""

import pandas as pd


def count_by(df: pd.DataFrame, column: str) -> pd.Series:
    """Count records by a given column, e.g. record_type or pillar."""
    return df[column].value_counts(dropna=False)


def get_indicator_history(df: pd.DataFrame, indicator_code: str) -> pd.DataFrame:
    """Return observation rows for one indicator, sorted by date."""
    history = df[
        (df["record_type"] == "observation") & (df["indicator_code"] == indicator_code)
    ].copy()
    history = history.sort_values("observation_date")
    return history[["observation_date", "value_numeric", "gender", "location", "confidence"]]


def calculate_growth_rates(history: pd.DataFrame) -> pd.DataFrame:
    """Add period-over-period change and percentage growth columns to an indicator history."""
    history = history.copy()
    history["change"] = history["value_numeric"].diff()
    history["pct_growth"] = history["value_numeric"].pct_change() * 100
    return history


def get_events_timeline(df: pd.DataFrame) -> pd.DataFrame:
    """Return all event rows sorted by date, for the timeline plot."""
    events = df[df["record_type"] == "event"].copy()
    events = events.sort_values("observation_date")
    return events[["record_id", "category", "indicator", "observation_date", "confidence"]]


def get_indicator_coverage(df: pd.DataFrame) -> pd.DataFrame:
    """Return a table of indicator_code vs number of observations and year range."""
    obs = df[df["record_type"] == "observation"].copy()
    coverage = obs.groupby("indicator_code").agg(
        pillar=("pillar", "first"),
        num_observations=("value_numeric", "count"),
        first_year=("fiscal_year", "min"),
        last_year=("fiscal_year", "max"),
    )
    return coverage.sort_values("pillar")


def build_correlation_matrix(df: pd.DataFrame, indicator_codes: list) -> pd.DataFrame:
    """
    Build a wide table (one row per year, one column per indicator) and return
    its correlation matrix. Indicators with less than 2 overlapping years are
    still included but will show NaN correlations, which is expected given how
    sparse this dataset is.
    """
    obs = df[(df["record_type"] == "observation") & (df["indicator_code"].isin(indicator_codes))]
    wide = obs.pivot_table(index="fiscal_year", columns="indicator_code", values="value_numeric")
    return wide.corr()
