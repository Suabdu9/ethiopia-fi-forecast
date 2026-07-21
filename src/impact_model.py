import pandas as pd
import numpy as np

MAGNITUDE_MAP = {
    "negligible": 0.01,
    "low": 0.03,
    "medium": 0.08,
    "high": 0.15
}


def build_association_matrix(df):
    """
    Create qualitative event-indicator matrix.
    """

    matrix = df.pivot_table(
        index="event_name",
        columns="related_indicator",
        values="impact_magnitude",
        aggfunc="first"
    )

    return matrix


def build_numeric_matrix(df):
    """
    Convert qualitative impacts to numeric scores.
    """

    numeric = df.copy()

    numeric["impact_score"] = (
        numeric["impact_magnitude"]
        .str.lower()
        .map(MAGNITUDE_MAP)
    )

    matrix = numeric.pivot_table(
        index="event_name",
        columns="related_indicator",
        values="impact_score",
        aggfunc="first"
    )

    return matrix


def validate_effect(before, after, estimate):

    observed = after - before

    return pd.DataFrame({
        "Observed Change":[observed],
        "Estimated Change":[estimate],
        "Absolute Error":[abs(observed-estimate)]
    })


def lagged_effect(months):
    """
    Return lag weight.
    """

    if months <= 3:
        return 1.0
    elif months <= 6:
        return 0.75
    elif months <= 12:
        return 0.5
    else:
        return 0.25