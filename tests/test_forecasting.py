"""Tests for src/forecasting.py"""

import pandas as pd

from src import forecasting


def make_history():
    return pd.DataFrame({
        "observation_date": ["2014-12-31", "2017-12-31", "2021-12-31", "2024-11-29"],
        "value_numeric": [22, 35, 46, 49],
    })


def test_logit_roundtrip():
    percent = pd.Series([22.0, 49.0])
    back = forecasting.from_logit(forecasting.to_logit(percent))
    assert round(back.iloc[0], 2) == 22.0
    assert round(back.iloc[1], 2) == 49.0


def test_fit_logit_trend_runs():
    model, base_year = forecasting.fit_logit_trend(make_history())
    assert base_year == 2014
    assert len(model.params) == 2


def test_predict_with_interval_shape():
    model, base_year = forecasting.fit_logit_trend(make_history())
    result = forecasting.predict_with_interval(model, base_year, [2025, 2026])
    assert list(result["year"]) == [2025, 2026]
    assert (result["lower_pi"] < result["forecast"]).all()
    assert (result["forecast"] < result["upper_pi"]).all()


def test_scenario_forecast_orders_scenarios():
    result = forecasting.scenario_forecast(
        make_history(), [2025, 2026],
        slope_multipliers={"optimistic": 1.5, "base": 1.0, "pessimistic": 0.5},
    )
    assert (result["optimistic"] >= result["base"]).all()
    assert (result["base"] >= result["pessimistic"]).all()


def test_anchor_scenario_forecast_caps_at_100():
    result = forecasting.anchor_scenario_forecast(
        anchor_value=95, anchor_year=2024, forecast_years=[2025, 2026],
        annual_pp_growth={"base": 10},
    )
    assert result["base"].max() <= 100
