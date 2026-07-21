"""
Ethiopia Financial Inclusion Dashboard

Run with: streamlit run dashboard/app.py
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src import config, eda, event_model, forecasting

st.set_page_config(page_title="Ethiopia Financial Inclusion Dashboard", layout="wide")


@st.cache_data
def load_data():
    main_df = pd.read_csv(config.ENRICHED_DATA_FILE, parse_dates=["observation_date"])
    impact_df = pd.read_csv(config.ENRICHED_IMPACT_FILE)
    access_forecast = pd.read_csv(config.PROCESSED_DATA_DIR / "access_forecast.csv")
    usage_forecast = pd.read_csv(config.PROCESSED_DATA_DIR / "usage_forecast.csv")
    return main_df, impact_df, access_forecast, usage_forecast


main_df, impact_df, access_forecast, usage_forecast = load_data()

st.sidebar.title("Ethiopia Financial Inclusion")
page = st.sidebar.radio("Go to", ["Overview", "Trends", "Forecasts", "Inclusion Projections"])

ACCESS_LATEST = eda.get_indicator_history(main_df, config.ACCESS_TARGET_INDICATOR)
ACCESS_LATEST = ACCESS_LATEST[ACCESS_LATEST["gender"] == "all"].iloc[-1]
USAGE_LATEST = eda.get_indicator_history(main_df, config.USAGE_TARGET_INDICATOR).iloc[-1]


# ---------------------------------------------------------------------------
# Overview page
# ---------------------------------------------------------------------------
if page == "Overview":
    st.title("Overview")
    st.write("Snapshot of where Ethiopia's financial inclusion stands right now.")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Account Ownership (2024)", f"{ACCESS_LATEST['value_numeric']:.0f}%", "+3pp since 2021")
    col2.metric("Digital Payment Adoption (2024)", f"{USAGE_LATEST['value_numeric']:.0f}%")
    col3.metric("Mobile Money Active Rate (2024)", "66%", help="Share of registered mobile money accounts active in the last 90 days")

    p2p_history = eda.get_indicator_history(main_df, "USG_P2P_COUNT")
    crossover_ratio = p2p_history["value_numeric"].iloc[-1] / p2p_history["value_numeric"].iloc[0]
    col4.metric("P2P Transaction Growth", f"{crossover_ratio:.1f}x", "2024 to 2025")

    st.subheader("P2P vs ATM: the crossover")
    st.write(
        "For the first time, interoperable P2P digital transfers have surpassed ATM cash "
        "withdrawals (October 2024). This is one of the clearest signs Usage is growing fast "
        "even while Access growth has slowed."
    )

    counts = eda.count_by(main_df, "record_type")
    fig = px.bar(x=counts.index, y=counts.values, labels={"x": "Record Type", "y": "Count"},
                 title="Dataset Composition by Record Type")
    st.plotly_chart(fig, width='stretch')

    st.subheader("Growth rate highlights")
    access_history = eda.get_indicator_history(main_df, config.ACCESS_TARGET_INDICATOR)
    access_history = access_history[access_history["gender"] == "all"]
    growth = eda.calculate_growth_rates(access_history)
    st.dataframe(growth[["observation_date", "value_numeric", "change", "pct_growth"]], width='stretch')


# ---------------------------------------------------------------------------
# Trends page
# ---------------------------------------------------------------------------
elif page == "Trends":
    st.title("Trends")
    st.write("Explore how individual indicators have moved over time.")

    indicator_options = sorted(main_df[main_df["record_type"] == "observation"]["indicator_code"].dropna().unique())
    selected_indicators = st.multiselect(
        "Choose indicators to compare", indicator_options, default=["ACC_OWNERSHIP", "ACC_MM_ACCOUNT"]
    )

    min_date = pd.to_datetime(main_df["observation_date"], format="mixed").min().date()
    max_date = pd.to_datetime(main_df["observation_date"], format="mixed").max().date()
    date_range = st.slider("Date range", min_value=min_date, max_value=max_date, value=(min_date, max_date))

    fig = go.Figure()
    for code in selected_indicators:
        history = eda.get_indicator_history(main_df, code)
        history = history[history["gender"] == "all"]
        history["observation_date"] = pd.to_datetime(history["observation_date"], format="mixed")
        history = history[
            (history["observation_date"].dt.date >= date_range[0])
            & (history["observation_date"].dt.date <= date_range[1])
        ]
        fig.add_trace(go.Scatter(x=history["observation_date"], y=history["value_numeric"],
                                  mode="lines+markers", name=code))

    fig.update_layout(title="Indicator Trends", xaxis_title="Date", yaxis_title="Value")
    st.plotly_chart(fig, width='stretch')

    st.subheader("Event timeline")
    events = eda.get_events_timeline(main_df)
    fig2 = px.scatter(events, x="observation_date", y="category", hover_name="indicator",
                       title="Events Over Time", labels={"observation_date": "Date", "category": "Event Category"})
    st.plotly_chart(fig2, width='stretch')

    st.subheader("Download data")
    st.download_button(
        "Download enriched dataset (CSV)",
        main_df.to_csv(index=False).encode("utf-8"),
        file_name="ethiopia_fi_enriched.csv",
    )


# ---------------------------------------------------------------------------
# Forecasts page
# ---------------------------------------------------------------------------
elif page == "Forecasts":
    st.title("Forecasts")
    st.write("Access and Usage forecasts for 2025-2027, built with limited historical data.")

    model_choice = st.radio("Access trend model", ["Recency-weighted (recommended)", "Naive full-history"])

    access_history = eda.get_indicator_history(main_df, config.ACCESS_TARGET_INDICATOR)
    access_history = access_history[access_history["gender"] == "all"]
    forecast_years = [2025, 2026, 2027]

    if model_choice == "Naive full-history":
        model, base_year = forecasting.fit_logit_trend(access_history)
        chosen_forecast = forecasting.predict_with_interval(model, base_year, forecast_years)
        st.warning(
            "This model fits a single trend across all 4 historical points, which is pulled "
            "up by the fast 2014-2021 growth phase. It likely overstates future growth - see "
            "the recency-weighted model for a more realistic base case."
        )
        y_col = "forecast"
    else:
        chosen_forecast = access_forecast
        y_col = "base"

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=access_history["observation_date"], y=access_history["value_numeric"],
                              mode="lines+markers", name="Actual", line=dict(color="black")))
    fig.add_trace(go.Scatter(x=chosen_forecast["year"], y=chosen_forecast[y_col],
                              mode="lines+markers", name="Forecast"))
    fig.update_layout(title="Account Ownership Rate Forecast", xaxis_title="Year", yaxis_title="% of adults")
    st.plotly_chart(fig, width='stretch')

    st.subheader("Usage forecast: Digital Payment Adoption")
    fig2 = px.line(usage_forecast, x="year", y=["optimistic", "base", "pessimistic"],
                    title="Digital Payment Adoption Forecast", labels={"value": "% of adults", "variable": "Scenario"})
    st.plotly_chart(fig2, width='stretch')

    st.subheader("Key projected milestones")
    st.write(f"- Account Ownership base case reaches **{access_forecast['base'].iloc[-1]:.0f}%** by 2027")
    st.write(f"- Digital Payment Adoption base case reaches **{usage_forecast['base'].iloc[-1]:.0f}%** by 2027")
    st.write("- Fayda Digital ID's effect on Account Ownership is expected to phase in by 2026")


# ---------------------------------------------------------------------------
# Inclusion Projections page
# ---------------------------------------------------------------------------
elif page == "Inclusion Projections":
    st.title("Inclusion Projections")
    st.write("Scenario view of Access, with progress toward the official NFIS-II target.")

    scenario = st.selectbox("Scenario", ["optimistic", "base", "pessimistic"])
    target_value = main_df[
        (main_df["record_type"] == "target") & (main_df["indicator_code"] == "ACC_OWNERSHIP")
    ]["value_numeric"].iloc[0]
    target_date = main_df[
        (main_df["record_type"] == "target") & (main_df["indicator_code"] == "ACC_OWNERSHIP")
    ]["observation_date"].iloc[0]

    access_history = eda.get_indicator_history(main_df, config.ACCESS_TARGET_INDICATOR)
    access_history = access_history[access_history["gender"] == "all"]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=access_history["observation_date"], y=access_history["value_numeric"],
                              mode="lines+markers", name="Actual", line=dict(color="black")))
    fig.add_trace(go.Scatter(x=access_forecast["year"], y=access_forecast[scenario],
                              mode="lines+markers", name=f"{scenario.capitalize()} forecast"))
    fig.add_hline(y=target_value, line_dash="dash", line_color="red",
                  annotation_text=f"NFIS-II target: {target_value:.0f}%")
    fig.update_layout(title="Progress Toward the NFIS-II Account Ownership Target",
                       xaxis_title="Year", yaxis_title="% of adults")
    st.plotly_chart(fig, width='stretch')

    gap = target_value - access_forecast[scenario].iloc[-1]
    st.write(f"Under the **{scenario}** scenario, Account Ownership reaches "
             f"**{access_forecast[scenario].iloc[-1]:.0f}%** by 2027, which is "
             f"**{gap:.0f} percentage points short** of the {target_value:.0f}% NFIS-II target.")

    st.subheader("Answers to the consortium's key questions")
    st.markdown("""
    **What drives financial inclusion in Ethiopia?** Product launches (Telebirr, M-Pesa) drive
    Usage strongly and quickly, but Access moves much more slowly, likely because most new
    mobile money users already had a bank account.

    **How do events affect outcomes?** See the Forecasts page and the event-indicator
    association matrix built in Task 3 - Telebirr and M-Pesa affect the most indicators, and
    infrastructure events (Fayda, 4G coverage) act as slower, longer-lag drivers.

    **How will inclusion look in 2026 and 2027?** Account Ownership is projected to reach
    roughly 51-55% by 2027 depending on scenario, still short of the NFIS-II target. Digital
    Payment Adoption is projected to grow faster, from 35% to roughly 39-56% by 2027, though
    this forecast rests on a single 2024 data point and should be treated as a rough estimate.
    """)
