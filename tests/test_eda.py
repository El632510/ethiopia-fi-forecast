"""Tests for src/eda.py"""

import pandas as pd

from src import eda


def make_sample_df():
    return pd.DataFrame({
        "record_type": ["observation", "observation", "event"],
        "indicator_code": ["ACC_OWNERSHIP", "ACC_OWNERSHIP", None],
        "value_numeric": [22, 35, None],
        "observation_date": ["2014-12-31", "2017-12-31", "2021-05-17"],
        "gender": ["all", "all", None],
        "location": ["national", "national", None],
        "confidence": ["high", "high", "high"],
        "pillar": ["ACCESS", "ACCESS", None],
        "fiscal_year": [2014, 2017, 2021],
        "category": [None, None, "policy"],
        "indicator": ["Account Ownership Rate", "Account Ownership Rate", "Test Event"],
        "record_id": ["REC_0001", "REC_0002", "EVT_0001"],
    })


def test_count_by():
    df = make_sample_df()
    counts = eda.count_by(df, "record_type")
    assert counts["observation"] == 2
    assert counts["event"] == 1


def test_get_indicator_history_sorted():
    df = make_sample_df()
    history = eda.get_indicator_history(df, "ACC_OWNERSHIP")
    assert list(history["value_numeric"]) == [22, 35]


def test_calculate_growth_rates():
    df = make_sample_df()
    history = eda.get_indicator_history(df, "ACC_OWNERSHIP")
    growth = eda.calculate_growth_rates(history)
    assert growth.iloc[1]["change"] == 13


def test_get_events_timeline():
    df = make_sample_df()
    events = eda.get_events_timeline(df)
    assert len(events) == 1
    assert events.iloc[0]["record_id"] == "EVT_0001"
