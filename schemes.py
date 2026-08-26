import pandas as pd


def load_schemes():
    """
    Load all government schemes from CSV.
    """

    df = pd.read_csv(
        "data/schemes.csv"
    )

    return df


def find_schemes(category):
    """
    Find schemes according to selected category.
    """

    df = load_schemes()

    filtered_df = df[
        df["category"] == category
    ]

    return filtered_df