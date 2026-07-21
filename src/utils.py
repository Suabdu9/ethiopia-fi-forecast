"""
Utility functions for Ethiopia Financial Inclusion Forecast Dashboard.
"""

from pathlib import Path
import pandas as pd


def get_project_root():
    """
    Returns project root directory.
    """

    return Path(__file__).resolve().parents[1]



def load_csv(path):
    """
    Safe CSV loader with error handling.
    """

    try:
        df = pd.read_csv(path)

        return df

    except FileNotFoundError:
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    except Exception as e:
        raise Exception(
            f"Could not load {path}: {e}"
        )



def clean_dates(df, column="observation_date"):
    """
    Convert date columns safely.
    """

    if column in df.columns:

        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    return df



def filter_indicator(
        df,
        indicator_code
):
    """
    Filter dataset by indicator.
    """

    if "indicator_code" not in df.columns:

        return pd.DataFrame()


    return df[
        df["indicator_code"]
        ==
        indicator_code
    ]



def format_percentage(value):

    if pd.isna(value):

        return "N/A"

    return f"{value:.1f}%"