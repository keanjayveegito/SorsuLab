import pandas as pd


def get_missing_value_summary(df):

    summary = []

    for column in df.columns:

        missing = int(df[column].isna().sum())

        summary.append({
            "column": column,
            "missing": missing,
            "percentage": round(
                (missing / len(df)) * 100, 2
            ) if len(df) > 0 else 0
        })

    return summary


def remove_duplicate_rows(df):

    original_rows = len(df)

    cleaned_df = df.drop_duplicates().copy()

    removed_rows = original_rows - len(cleaned_df)

    return cleaned_df, removed_rows


def get_preprocessing_summary(df, settings):

    numeric_columns = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    return {
        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,
        "missing_values": int(df.isna().sum().sum()),
        "numeric_imputation": settings["numeric_imputation"],
        "categorical_imputation": settings["categorical_imputation"],
        "scaling": settings["scaling"],
        "encoding": settings["encoding"]
    }