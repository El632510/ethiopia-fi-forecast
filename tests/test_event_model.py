"""Tests for src/event_model.py"""

import pandas as pd

from src import event_model


def test_magnitude_to_score():
    assert event_model.magnitude_to_score("high") == 3
    assert event_model.magnitude_to_score("medium") == 2
    assert event_model.magnitude_to_score("unknown") == 0


def test_direction_to_sign():
    assert event_model.direction_to_sign("increase") == 1
    assert event_model.direction_to_sign("decrease") == -1
    assert event_model.direction_to_sign("stabilize") == 0


def make_main_df():
    return pd.DataFrame({
        "record_id": ["EVT_0001"],
        "record_type": ["event"],
        "category": ["product_launch"],
        "indicator": ["Test Launch"],
        "observation_date": ["2021-01-01"],
    })


def make_impact_df():
    return pd.DataFrame({
        "record_id": ["IMP_0001"],
        "parent_id": ["EVT_0001"],
        "pillar": ["ACCESS"],
        "related_indicator": ["ACC_OWNERSHIP"],
        "impact_direction": ["increase"],
        "impact_magnitude": ["high"],
        "impact_estimate": [15],
        "lag_months": [12],
        "evidence_basis": ["literature"],
        "comparable_country": ["Kenya"],
        "confidence": ["medium"],
    })


def test_build_impact_summary():
    summary = event_model.build_impact_summary(make_main_df(), make_impact_df())
    assert summary.iloc[0]["event_name"] == "Test Launch"
    assert summary.iloc[0]["signed_score"] == 3


def test_build_association_matrix():
    matrix = event_model.build_association_matrix(make_main_df(), make_impact_df())
    assert matrix.loc["Test Launch", "ACC_OWNERSHIP"] == 3


def test_get_actual_change():
    main_df = pd.DataFrame({
        "record_type": ["observation", "observation"],
        "indicator_code": ["ACC_OWNERSHIP", "ACC_OWNERSHIP"],
        "gender": ["all", "all"],
        "value_numeric": [46, 49],
        "observation_date": ["2021-12-31", "2024-11-29"],
    })
    change = event_model.get_actual_change(main_df, "ACC_OWNERSHIP", "2021-12-31", "2024-11-29")
    assert change == 3
