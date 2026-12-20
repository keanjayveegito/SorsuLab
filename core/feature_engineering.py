import pandas as pd


def create_derived_feature(
    df,
    first_column,
    second_column,
    operation,
    new_column_name
):
    if first_column not in df.columns:
        raise ValueError("First column does not exist.")

    if second_column not in df.columns:
        raise ValueError("Second column does not exist.")

    if first_column == second_column:
        raise ValueError("Please select two different columns.")

    if new_column_name in df.columns:
        raise ValueError("A column with that name already exists.")

    if not new_column_name.strip():
        raise ValueError("Please provide a feature name.")

    if not pd.api.types.is_numeric_dtype(df[first_column]):
        raise ValueError("First column must contain numeric values.")

    if not pd.api.types.is_numeric_dtype(df[second_column]):
        raise ValueError("Second column must contain numeric values.")

    result = df.copy()

    if operation == "Addition":
        result[new_column_name] = (
            result[first_column] + result[second_column]
        )

    elif operation == "Subtraction":
        result[new_column_name] = (
            result[first_column] - result[second_column]
        )

    elif operation == "Multiplication":
        result[new_column_name] = (
            result[first_column] * result[second_column]
        )

    elif operation == "Division":
        result[new_column_name] = (
            result[first_column] / result[second_column].replace(0, pd.NA)
        )

    else:
        raise ValueError("Invalid mathematical operation.")

    return result


def extract_date_component(
    df,
    source_column,
    component,
    new_column_name
):
    if source_column not in df.columns:
        raise ValueError("Selected date column does not exist.")

    if new_column_name in df.columns:
        raise ValueError("A column with that name already exists.")

    if not new_column_name.strip():
        raise ValueError("Please provide a feature name.")

    result = df.copy()

    dates = pd.to_datetime(
        result[source_column],
        errors="coerce"
    )

    if component == "Year":
        result[new_column_name] = dates.dt.year

    elif component == "Month":
        result[new_column_name] = dates.dt.month

    elif component == "Day":
        result[new_column_name] = dates.dt.day

    else:
        raise ValueError("Invalid date component.")

    return result