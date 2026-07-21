import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path
import sys


# Allow importing src
sys.path.append(
    str(Path(__file__).resolve().parents[1])
)


from src.utils import (
    get_project_root,
    clean_dates
)



# -------------------------
# Configuration
# -------------------------

st.set_page_config(
    page_title="Ethiopia Financial Inclusion Forecast",
    page_icon="🇪🇹",
    layout="wide"
)



ROOT = get_project_root()



DATA_PATH = (
    ROOT
    /
    "data"
    /
    "processed"
    /
    "ethiopia_fi_enriched_data.csv"
)



FORECAST_PATH = (
    ROOT
    /
    "data"
    /
    "processed"
    /
    "forecast_table.csv"
)



# -------------------------
# Loading
# -------------------------

@st.cache_data
def load_data():

    data = pd.read_csv(
        DATA_PATH
    )

    forecast = pd.read_csv(
        FORECAST_PATH
    )


    data = clean_dates(
        data
    )


    return data, forecast



try:

    data, forecast = load_data()

except Exception as e:

    st.error(
        f"Data loading failed: {e}"
    )

    st.stop()



# -------------------------
# Sidebar
# -------------------------


st.sidebar.title(
    "🇪🇹 Dashboard Navigation"
)


page = st.sidebar.radio(
    "Go to",
    [
        "Overview",
        "Trends",
        "Event Impacts",
        "Forecasts",
        "Inclusion Projection"
    ]
)



# -------------------------
# Overview
# -------------------------

if page == "Overview":


    st.title(
        "Ethiopia Digital Financial Transformation"
    )


    st.markdown(
        """
        Interactive dashboard developed for stakeholders
        including development finance institutions,
        mobile network operators, and the National Bank
        of Ethiopia.
        """
    )


    c1,c2,c3,c4 = st.columns(4)


    c1.metric(
        "Account Ownership",
        "49%",
        "+3pp since 2021"
    )


    c2.metric(
        "Mobile Money Accounts",
        "9.45%",
        "+101% growth"
    )


    c3.metric(
        "P2P Transactions",
        "128.3M",
        "+158% YoY"
    )


    c4.metric(
        "P2P / ATM Ratio",
        "1.08",
        "Digital payments lead"
    )



    st.subheader(
        "Key Drivers"
    )


    st.info(
        """
        Main financial inclusion drivers:

        • Mobile money expansion
        • Fayda Digital ID adoption
        • Network infrastructure growth
        • Digital payment ecosystem development
        """
    )



# -------------------------
# Trends
# -------------------------

elif page == "Trends":


    st.title(
        "Financial Inclusion Trends"
    )


    indicators = data[
        "indicator_code"
    ].dropna().unique()


    selected = st.selectbox(
        "Select Indicator",
        indicators
    )


    trend = data[
        data["indicator_code"]
        ==
        selected
    ].copy()


    trend = trend.sort_values(
        "observation_date"
    )


    if len(trend):


        fig = px.line(
            trend,
            x="observation_date",
            y="value_numeric",
            markers=True,
            title=selected
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    else:

        st.warning(
            "No data available"
        )



# -------------------------
# Event Impacts
# -------------------------

elif page == "Event Impacts":


    st.title(
        "Event Impact Analysis"
    )


    events = data[
        data["record_type"]
        ==
        "event"
    ].copy()


    if len(events):

        events["observation_date"] = pd.to_datetime(
            events["observation_date"],
            errors="coerce"
        )


        fig = px.scatter(
            events,
            x="observation_date",
            y="indicator_code",
            color="category",
            hover_data=[
                "value_text",
                "source_name"
            ],
            title="Financial Inclusion Event Timeline"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    else:

        st.warning(
            "No event records found"
        )



# -------------------------
# Forecasts
# -------------------------

elif page == "Forecasts":


    st.title(
        "2025-2027 Forecasts"
    )


    scenario = st.selectbox(
        "Scenario",
        [
            "Baseline",
            "Optimistic",
            "Pessimistic"
        ]
    )


    fig = go.Figure()


    fig.add_trace(
        go.Scatter(
            x=forecast["year"],
            y=forecast[scenario],
            mode="lines+markers",
            name=scenario
        )
    )


    fig.add_trace(
        go.Scatter(
            x=list(forecast["year"])
            +
            list(forecast["year"][::-1]),

            y=list(forecast["Upper95"])
            +
            list(forecast["Lower95"][::-1]),

            fill="toself",
            name="Uncertainty Range"
        )
    )


    fig.update_layout(
        title=
        "Account Ownership Forecast"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    st.download_button(
        "Download Forecast Data",
        forecast.to_csv(index=False),
        file_name="forecast_table.csv"
    )



# -------------------------
# Projection
# -------------------------

elif page == "Inclusion Projection":


    st.title(
        "Progress Toward Financial Inclusion Target"
    )


    current = 49

    target = 60


    projected = float(
        forecast.iloc[-1]["Baseline"]
    )


    st.metric(
        "2027 Projection",
        f"{projected:.1f}%"
    )


    st.progress(
        min(
            projected / target,
            1
        )
    )


    st.markdown(
        f"""
        ### Consortium Questions

        **What drives inclusion?**

        Mobile money, digital ID,
        connectivity and payment infrastructure.

        **Projected direction**

        Current: {current}%

        Target: {target}%

        Forecast suggests continued progress
        toward broader digital financial access.

        **Largest uncertainties**

        - Active usage vs registered accounts
        - Gender access gap
        - Future policy environment
        """
    )