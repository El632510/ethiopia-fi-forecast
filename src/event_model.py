"""Event impact modeling helpers: association matrix and impact scoring."""

import pandas as pd

MAGNITUDE_SCORES = {"negligible": 0.5, "low": 1, "medium": 2, "high": 3}
DIRECTION_SIGNS = {"increase": 1, "decrease": -1, "stabilize": 0, "mixed": 0}


def magnitude_to_score(magnitude: str) -> float:
    """Convert a categorical impact_magnitude into a numeric score."""
    return MAGNITUDE_SCORES.get(magnitude, 0)


def direction_to_sign(direction: str) -> int:
    """Convert impact_direction into +1, -1, or 0."""
    return DIRECTION_SIGNS.get(direction, 0)


def build_impact_summary(main_df: pd.DataFrame, impact_df: pd.DataFrame) -> pd.DataFrame:
    """Join impact_links to their parent events, so each row shows event + indicator + effect."""
    events = main_df[main_df["record_type"] == "event"][
        ["record_id", "category", "indicator", "observation_date"]
    ].rename(columns={"indicator": "event_name", "observation_date": "event_date"})

    summary = impact_df.merge(events, left_on="parent_id", right_on="record_id", suffixes=("", "_event"))
    summary["signed_score"] = summary.apply(
        lambda row: direction_to_sign(row["impact_direction"]) * magnitude_to_score(row["impact_magnitude"]),
        axis=1,
    )
    return summary[[
        "parent_id", "event_name", "category", "event_date", "related_indicator", "pillar",
        "impact_direction", "impact_magnitude", "signed_score", "impact_estimate",
        "lag_months", "evidence_basis", "comparable_country", "confidence",
    ]]


def build_association_matrix(main_df: pd.DataFrame, impact_df: pd.DataFrame) -> pd.DataFrame:
    """Build an events x indicators matrix using the signed magnitude score.

    Most cells are empty on purpose - only documented event-indicator links get a value,
    which is the expected shape for an association matrix (see Building Association
    Matrices reference deck).
    """
    summary = build_impact_summary(main_df, impact_df)
    matrix = summary.pivot_table(
        index="event_name", columns="related_indicator", values="signed_score", aggfunc="first"
    )
    return matrix


def get_actual_change(main_df: pd.DataFrame, indicator_code: str, start_date: str, end_date: str) -> float:
    """Return the actual change in an indicator's value between two observation dates."""
    obs = main_df[
        (main_df["record_type"] == "observation")
        & (main_df["indicator_code"] == indicator_code)
        & (main_df["gender"] == "all")
    ].copy()
    obs["observation_date"] = pd.to_datetime(obs["observation_date"])
    start_value = obs[obs["observation_date"] == pd.to_datetime(start_date)]["value_numeric"].iloc[0]
    end_value = obs[obs["observation_date"] == pd.to_datetime(end_date)]["value_numeric"].iloc[0]
    return end_value - start_value
