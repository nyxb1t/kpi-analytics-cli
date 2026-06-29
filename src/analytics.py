import pandas as pd

from config import DATASET_PATH, TECH_COLUMN, KPI_COLUMN


def load_dataset():
    """
    Loads the KPI dataset.

    Returns:
        pandas.DataFrame: Loaded KPI dataset.
    """
    try:
        return pd.read_csv(DATASET_PATH)
    except FileNotFoundError:
        print("Error: Dataset not found.")
        exit()


def get_kpi_names(df):
    """
    Returns a sorted list of unique KPI names.

    Args:
        df (pandas.DataFrame): KPI dataset.

    Returns:
        list: Sorted unique KPI names.
    """
    return sorted(df[KPI_COLUMN].dropna().unique())


def query_kpi(df, kpi_name, technology, circle):
    """
    Searches for a KPI value based on KPI name,
    technology, and circle.

    Args:
        df (pandas.DataFrame): KPI dataset.
        kpi_name (str): KPI name.
        technology (str): Technology (2G/3G/4G/5G).
        circle (str): Telecom circle.

    Returns:
        float | list:
            KPI value if found,
            otherwise a list of error codes.
    """

    errors = []

    if circle.upper() not in df.columns:
        errors.append("INVALID_CIRCLE")

    if not df[KPI_COLUMN].str.lower().eq(kpi_name.lower()).any():
        errors.append("INVALID_KPI")

    if not df[TECH_COLUMN].str.lower().eq(technology.lower()).any():
        errors.append("INVALID_TECH")

    if errors:
        return errors

    result = df[
        (df[KPI_COLUMN].str.lower() == kpi_name.lower()) &
        (df[TECH_COLUMN].str.lower() == technology.lower())
    ]

    if result.empty:
        return ["NO_MATCH"]

    return result.iloc[0][circle.upper()]