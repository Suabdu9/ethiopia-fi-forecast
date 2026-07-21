import os
import pandas as pd


def load_financial_data(path):

    try:

        if not os.path.exists(path):
            raise FileNotFoundError(
                f"Missing file: {path}"
            )


        df = pd.read_csv(path)


        required = [
            "record_id",
            "record_type",
            "indicator_code"
        ]


        missing = set(required)-set(df.columns)


        if missing:
            raise ValueError(
                f"Missing columns: {missing}"
            )


        df["observation_date"] = pd.to_datetime(
            df["observation_date"],
            errors="coerce"
        )


        return df


    except Exception as e:

        print(
            f"Data loading failed: {e}"
        )

        return pd.DataFrame()
    


def load_data():

    data = pd.read_excel(
        "../data/raw/ethiopia_fi_unified_data.xlsx",
        sheet_name="ethiopia_fi_unified_data"
    )

    impact = pd.read_excel(
        "../data/raw/ethiopia_fi_unified_data.xlsx",
        sheet_name="Impact_sheet"
    )

    return data, impact