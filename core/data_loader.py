import pandas as pd


def load_dataset(file_path):
    """
    Load a CSV dataset.

    Returns:
        pandas.DataFrame
    """

    try:
        try:
            df = pd.read_csv(file_path, encoding="utf-8-sig")
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding="cp1252")

        if df.empty:
            raise ValueError("The selected CSV file contains no data.")

        if len(df.columns) == 0:
            raise ValueError("The CSV file contains no columns.")

        return df

    except pd.errors.EmptyDataError:
        raise ValueError("The selected CSV file is empty.")

    except pd.errors.ParserError:
        raise ValueError(
            "Unable to parse the CSV file. Please check its format."
        )


def get_dataset_information(df):

    information = {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_information": []
    }

    for column in df.columns:

        information["column_information"].append({

            "name": str(column),

            "data_type": str(df[column].dtype),

            "missing": int(df[column].isnull().sum()),

            "unique": int(df[column].nunique())

        })

    return information