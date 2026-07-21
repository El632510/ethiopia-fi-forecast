"""Forecasting helpers for bounded rate indicators with limited data.

Follows the approach from the Forecasting Approaches for Limited Data reference:
fit a simple trend on the logit scale (keeps forecasts between 0 and 100), use
statsmodels prediction intervals for statistical uncertainty, and build
optimistic/base/pessimistic scenarios for structural uncertainty.
"""

from typing import Dict

import numpy as np
import pandas as pd
import statsmodels.api as sm


def to_logit(percent: pd.Series) -> pd.Series:
    """Convert a percentage (0-100) to the logit scale."""
    p = percent / 100
    return np.log(p / (1 - p))


def from_logit(logit_values: pd.Series) -> pd.Series:
    """Convert logit-scale values back to a percentage (0-100)."""
    p = 1 / (1 + np.exp(-logit_values))
    return p * 100


def fit_logit_trend(history: pd.DataFrame, date_col: str = "observation_date", value_col: str = "value_numeric"):
    """Fit a linear trend (t -> logit(value)) using OLS. Returns the fitted model and base year."""
    history = history.copy()
    history[date_col] = pd.to_datetime(history[date_col])
    base_year = history[date_col].dt.year.min()
    t = history[date_col].dt.year - base_year
    y = to_logit(history[value_col])

    X = sm.add_constant(t)
    model = sm.OLS(y, X).fit()
    return model, base_year


def predict_with_interval(model, base_year: int, years: list, alpha: float = 0.05) -> pd.DataFrame:
    """Predict values for future years with a prediction interval, back on the percent scale."""
    t = pd.Series([year - base_year for year in years])
    X = sm.add_constant(t, has_constant="add")
    prediction = model.get_prediction(X)
    summary = prediction.summary_frame(alpha=alpha)

    return pd.DataFrame({
        "year": years,
        "forecast": from_logit(summary["mean"]),
        "lower_ci": from_logit(summary["mean_ci_lower"]),
        "upper_ci": from_logit(summary["mean_ci_upper"]),
        "lower_pi": from_logit(summary["obs_ci_lower"]),
        "upper_pi": from_logit(summary["obs_ci_upper"]),
    })


def scenario_forecast(
    history: pd.DataFrame,
    forecast_years: list,
    slope_multipliers: Dict[str, float],
    date_col: str = "observation_date",
    value_col: str = "value_numeric",
) -> pd.DataFrame:
    """
    Build optimistic/base/pessimistic scenarios by adjusting the fitted trend slope.
    All scenarios are anchored at the last actual observed value, so they diverge
    going forward instead of jumping at the start of the forecast.
    """
    model, base_year = fit_logit_trend(history, date_col, value_col)
    slope = model.params.iloc[1]

    history = history.copy()
    history[date_col] = pd.to_datetime(history[date_col])
    last_row = history.sort_values(date_col).iloc[-1]
    anchor_year = last_row[date_col].year
    anchor_logit = to_logit(pd.Series([last_row[value_col]])).iloc[0]

    results = {"year": forecast_years}
    for scenario_name, multiplier in slope_multipliers.items():
        scenario_slope = slope * multiplier
        forecasts = [
            from_logit(pd.Series([anchor_logit + scenario_slope * (year - anchor_year)])).iloc[0]
            for year in forecast_years
        ]
        results[scenario_name] = forecasts

    return pd.DataFrame(results)


def anchor_scenario_forecast(
    anchor_value: float,
    anchor_year: int,
    forecast_years: list,
    annual_pp_growth: Dict[str, float],
) -> pd.DataFrame:
    """
    Simple scenario forecast for indicators with too little history to fit a trend.
    Grows the anchor value by a fixed number of percentage points per year, capped at 100.
    """
    results = {"year": forecast_years}
    for scenario_name, pp_growth in annual_pp_growth.items():
        forecasts = [
            min(anchor_value + pp_growth * (year - anchor_year), 100)
            for year in forecast_years
        ]
        results[scenario_name] = forecasts

    return pd.DataFrame(results)
