"""Tests for src/validation.py"""

import pandas as pd

from src import validation


def make_sample_df():
    return pd.DataFrame({
        "record_id": ["REC_0001", "REC_0002"],
        "record_type": ["observation", "observation"],
        "category": [None, None],
        "pillar": ["ACCESS", "ACCESS"],
        "indicator": ["Account Ownership Rate", "Account Ownership Rate"],
        "indicator_code": ["ACC_OWNERSHIP", "ACC_OWNERSHIP"],
        "value_numeric": [22, 35],
        "observation_date": ["2014-12-31", "2017-12-31"],
        "source_name": ["Global Findex", "Global Findex"],
        "source_type": ["survey", "survey"],
        "confidence": ["high", "high"],
    })


def test_check_required_columns_passes_on_valid_data():
    df = make_sample_df()
    assert validation.check_required_columns(df) == []


def test_check_required_columns_flags_missing_column():
    df = make_sample_df().drop(columns=["confidence"])
    missing = validation.check_required_columns(df)
    assert "confidence" in missing


def test_check_duplicate_record_ids():
    df = make_sample_df()
    df.loc[1, "record_id"] = "REC_0001"
    dupes = validation.check_duplicate_record_ids(df)
    assert "REC_0001" in dupes.index


def test_check_valid_pillars_flags_bad_value():
    df = make_sample_df()
    df.loc[0, "pillar"] = "NOT_A_PILLAR"
    bad = validation.check_valid_pillars(df)
    assert len(bad) == 1


def test_check_valid_confidence_flags_bad_value():
    df = make_sample_df()
    df.loc[0, "confidence"] = "very_sure"
    bad = validation.check_valid_confidence(df)
    assert len(bad) == 1
