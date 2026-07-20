import pandas as pd
import os


def test_enriched_dataset_exists():

    path = "data/processed/ethiopia_fi_enriched_data.csv"

    assert os.path.exists(path)



def test_dataset_loads():

    path = "data/processed/ethiopia_fi_enriched_data.csv"

    df = pd.read_csv(path)

    assert len(df) > 0



def test_required_columns_exist():

    df = pd.read_csv(
        "data/processed/ethiopia_fi_enriched_data.csv"
    )


    required_columns = [
        "record_id",
        "record_type",
        "pillar",
        "indicator",
        "value_numeric",
        "confidence"
    ]


    for column in required_columns:

        assert column in df.columns