import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression


def prepare_forecast_data(df, indicator):

    data = df.copy()

    data = data[
        (data["record_type"] == "observation")
        &
        (data["indicator"] == indicator)
    ]

    data = data.dropna(
        subset=["observation_date", "value_numeric"]
    )

    data["year"] = (
        pd.to_datetime(data["observation_date"])
        .dt.year
    )

    return (
        data[["year", "value_numeric"]]
        .sort_values("year")
    )


def linear_forecast(data,end_year=2027):

    X=data[["year"]]

    y=data["value_numeric"]

    model=LinearRegression()

    model.fit(X,y)

    future=pd.DataFrame({
        "year":np.arange(
            data.year.min(),
            end_year+1
        )
    })

    future["trend"]=model.predict(
        future[["year"]]
    )

    return future,model


def build_scenarios(forecast):
    """
    Generate forecast scenarios and uncertainty ranges.

    Creates:
    - Baseline forecast from event-adjusted prediction
    - Optimistic scenario (+3 percentage points)
    - Pessimistic scenario (-3 percentage points)
    - Approximate uncertainty interval (+/-2 percentage points)

    Note:
    Due to sparse Findex observations, uncertainty represents
    planning ranges rather than statistically estimated confidence intervals.
    """

    forecast = forecast.copy()

    forecast["Baseline"] = (
        forecast["event_forecast"]
    )

    forecast["Optimistic"] = (
        forecast["Baseline"] + 3
    )

    forecast["Pessimistic"] = (
        forecast["Baseline"] - 3
    )

    forecast["Lower95"] = (
        forecast["Baseline"] - 2
    )

    forecast["Upper95"] = (
        forecast["Baseline"] + 2
    )

    return forecast


def apply_event_adjustment(forecast):

    forecast = forecast.copy()

    adjustments = {
        2025: 1.2,
        2026: 2.0,
        2027: 3.0
    }

    forecast["event_adjustment"] = (
        forecast["year"]
        .map(adjustments)
        .fillna(0)
    )

    forecast["event_forecast"] = (
        forecast["trend"]
        + forecast["event_adjustment"]
    )

    return forecast