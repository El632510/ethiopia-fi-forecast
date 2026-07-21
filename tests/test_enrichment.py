"""Tests for src/enrichment.py"""

import pandas as pd

from src import enrichment


def make_sample_df():
    return pd.DataFrame({
        "record_id": ["REC_0001", "REC_0002"],
        "record_type": ["observation", "observation"],
    })


def test_next_record_id_increments():
    df = make_sample_df()
    assert enrichment.next_record_id(df, "REC") == "REC_0003"


def test_next_record_id_starts_at_one_when_prefix_missing():
    df = make_sample_df()
    assert enrichment.next_record_id(df, "EVT") == "EVT_0001"


def test_add_observation_appends_row():
    df = make_sample_df()
    result = enrichment.add_observation(
        df,
        pillar="ACCESS",
        indicator="Test Indicator",
        indicator_code="TEST_CODE",
        value_numeric=10,
        observation_date="2024-01-01",
        source_name="Test Source",
        source_url="https://example.com",
        confidence="high",
        collected_by="Tester",
        collection_date="2024-01-01",
        original_text="test",
        notes="test",
    )
    assert len(result) == len(df) + 1
    assert result.iloc[-1]["record_type"] == "observation"


def test_add_event_leaves_pillar_empty():
    df = make_sample_df()
    result = enrichment.add_event(
        df,
        category="policy",
        indicator="Test Event",
        observation_date="2024-01-01",
        source_name="Test Source",
        source_url="https://example.com",
        confidence="high",
        collected_by="Tester",
        collection_date="2024-01-01",
        notes="test",
    )
    assert "pillar" not in result.columns or pd.isna(result.iloc[-1].get("pillar"))
