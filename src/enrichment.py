"""Helpers for adding new records to the unified dataset."""

from typing import Optional

import pandas as pd

from src import config


def next_record_id(df: pd.DataFrame, prefix: str) -> str:
    """Generate the next record_id for a given prefix, e.g. REC, EVT, IMP."""
    existing = df["record_id"][df["record_id"].str.startswith(prefix)]
    numbers = existing.str.extract(r"(\d+)")[0].astype(int)
    next_number = numbers.max() + 1 if len(numbers) > 0 else 1
    return f"{prefix}_{next_number:04d}"


def add_observation(
    df: pd.DataFrame,
    pillar: str,
    indicator: str,
    indicator_code: str,
    value_numeric: float,
    observation_date: str,
    source_name: str,
    source_url: str,
    confidence: str,
    collected_by: str,
    collection_date: str,
    original_text: str,
    notes: str,
    gender: str = "all",
    location: str = "national",
) -> pd.DataFrame:
    """Add a new observation row and return the updated dataframe."""
    record_id = next_record_id(df, "REC")
    new_row = {
        "record_id": record_id,
        "record_type": "observation",
        "pillar": pillar,
        "indicator": indicator,
        "indicator_code": indicator_code,
        "value_numeric": value_numeric,
        "observation_date": observation_date,
        "gender": gender,
        "location": location,
        "source_name": source_name,
        "source_url": source_url,
        "confidence": confidence,
        "collected_by": collected_by,
        "collection_date": collection_date,
        "original_text": original_text,
        "notes": notes,
    }
    return pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)


def add_event(
    df: pd.DataFrame,
    category: str,
    indicator: str,
    observation_date: str,
    source_name: str,
    source_url: str,
    confidence: str,
    collected_by: str,
    collection_date: str,
    notes: str,
) -> pd.DataFrame:
    """Add a new event row. Pillar is left empty on purpose, per the schema."""
    record_id = next_record_id(df, "EVT")
    new_row = {
        "record_id": record_id,
        "record_type": "event",
        "category": category,
        "indicator": indicator,
        "observation_date": observation_date,
        "source_name": source_name,
        "source_url": source_url,
        "confidence": confidence,
        "collected_by": collected_by,
        "collection_date": collection_date,
        "notes": notes,
    }
    return pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)


def add_impact_link(
    impact_df: pd.DataFrame,
    parent_id: str,
    pillar: str,
    related_indicator: str,
    impact_direction: str,
    impact_magnitude: str,
    lag_months: int,
    evidence_basis: str,
    confidence: str,
    collected_by: str,
    collection_date: str,
    notes: str,
    impact_estimate: Optional[float] = None,
    comparable_country: Optional[str] = None,
) -> pd.DataFrame:
    """Add a new impact_link row and return the updated impact dataframe."""
    record_id = next_record_id(impact_df, "IMP")
    new_row = {
        "record_id": record_id,
        "parent_id": parent_id,
        "record_type": "impact_link",
        "pillar": pillar,
        "related_indicator": related_indicator,
        "impact_direction": impact_direction,
        "impact_magnitude": impact_magnitude,
        "impact_estimate": impact_estimate,
        "lag_months": lag_months,
        "evidence_basis": evidence_basis,
        "comparable_country": comparable_country,
        "confidence": confidence,
        "collected_by": collected_by,
        "collection_date": collection_date,
        "notes": notes,
    }
    return pd.concat([impact_df, pd.DataFrame([new_row])], ignore_index=True)


def log_enrichment(record_id: str, record_type: str, description: str, source_url: str) -> None:
    """Append one line to the enrichment log file."""
    config.ENRICHMENT_LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(config.ENRICHMENT_LOG_FILE, "a") as f:
        f.write(f"- **{record_id}** ({record_type}): {description}. Source: {source_url}\n")
