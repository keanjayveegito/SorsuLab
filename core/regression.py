import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    StandardScaler,
    MinMaxScaler,
    OneHotEncoder,
    OrdinalEncoder
)


def train_regression(
    df,
    target_column,
    feature_columns,
    test_size=0.2,
    random_state=42,
    model_type="Linear Regression",
    preprocessing_settings=None
):
    """
    Train and evaluate a regression model.

    All preprocessing steps are fitted using training data only.
    """

    # ==========================================
    # DATA VALIDATION
    # ==========================================

    if df is None or df.empty:
        raise ValueError("No dataset is currently loaded.")

    if target_column not in df.columns:
        raise ValueError("The selected target column does not exist.")

    if not feature_columns:
        raise ValueError("Please select at least one predictor column.")

    if target_column in feature_columns:
        raise ValueError("The target column cannot be used as a predictor.")

    if len(feature_columns) != len(set(feature_columns)):
        raise ValueError("Duplicate predictor selections are not allowed.")

    for column in feature_columns:
        if column not in df.columns:
            raise ValueError(
                f"The selected predictor '{column}' does not exist."
            )

    if not 0.1 <= test_size <= 0.5:
        raise ValueError("Test size must be between 10% and 50%.")

    if not pd.api.types.is_numeric_dtype(df[target_column]):
        raise ValueError(
            "Regression requires a numerical target column."
        )

    # ==========================================
    # PREPROCESSING SETTINGS
    # ==========================================

    settings = preprocessing_settings or {}

    numeric_imputation = settings.get(
        "numeric_imputation", "Median"
    )

    categorical_imputation = settings.get(
        "categorical_imputation", "Most Frequent"
    )

    scaling = settings.get(
        "scaling", "Standardization"
    )

    encoding = settings.get(
        "encoding", "One-Hot Encoding"
    )

    numeric_strategies = {
        "Mean": "mean",
        "Median": "median",
        "Most Frequent": "most_frequent"
    }

    if numeric_imputation not in numeric_strategies:
        raise ValueError("Invalid numeric imputation setting.")

    if categorical_imputation not in [
        "Most Frequent",
        "Constant",
        "Drop Rows"
    ]:
        raise ValueError("Invalid categorical imputation setting.")

    if scaling not in [
        "Standardization",
        "Min-Max Scaling",
        "No Scaling",
        "None"
    ]:
        raise ValueError("Invalid scaling setting.")

    if encoding not in [
        "One-Hot Encoding",
        "Ordinal Encoding"
    ]:
        raise ValueError("Invalid categorical encoding setting.")

    # ==========================================
    # PREPARE DATA
    # ==========================================

    working_df = df[
        [target_column] + feature_columns
    ].copy()

    original_rows = len(working_df)

    # Remove records with missing target values.
    working_df = working_df.dropna(
        subset=[target_column]
    )

    removed_target_rows = original_rows - len(working_df)

    # ==========================================
    # IDENTIFY PREDICTOR TYPES
    # ==========================================

    X = working_df[feature_columns]

    numeric_columns = X.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_columns = X.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    unsupported_columns = [
        column for column in feature_columns
        if column not in numeric_columns
        and column not in categorical_columns
    ]

    if unsupported_columns:
        raise ValueError(
            "Unsupported predictor columns: "
            + ", ".join(unsupported_columns)
        )

    if not numeric_columns and not categorical_columns:
        raise ValueError(
            "No usable numeric or categorical predictors were found."
        )

    # ==========================================
    # HANDLE CATEGORICAL DROP ROWS
    # ==========================================

    removed_missing_rows = 0

    if categorical_imputation == "Drop Rows" and categorical_columns:

        before_drop = len(working_df)

        working_df = working_df.dropna(
            subset=categorical_columns
        )

        removed_missing_rows = before_drop - len(working_df)

        X = working_df[feature_columns]

    # ==========================================
    # CHECK USABLE ROWS
    # ==========================================

    if len(working_df) < 5:
        raise ValueError(
            "Not enough usable rows after missing-value handling. "
            "At least 5 rows are required."
        )

    X = working_df[feature_columns]
    y = working_df[target_column]

    # ==========================================
    # NUMERIC PREPROCESSING
    # ==========================================

    numeric_strategy = numeric_strategies[numeric_imputation]

    if scaling == "Min-Max Scaling":
        scaler = MinMaxScaler()

    elif scaling in ["No Scaling", "None"]:
        scaler = "passthrough"

    else:
        scaler = StandardScaler()

    transformers = []

    if numeric_columns:

        numeric_pipeline = Pipeline(
            steps=[
                (
                    "imputer",
                    SimpleImputer(strategy=numeric_strategy)
                ),
                (
                    "scaler",
                    scaler
                )
            ]
        )

        transformers.append(
            ("numeric", numeric_pipeline, numeric_columns)
        )

    # ==========================================
    # CATEGORICAL PREPROCESSING
    # ==========================================

    if categorical_columns:

        if categorical_imputation == "Constant":

            categorical_imputer = SimpleImputer(
                strategy="constant",
                fill_value="Unknown"
            )

        else:

            categorical_imputer = SimpleImputer(
                strategy="most_frequent"
            )

        if encoding == "Ordinal Encoding":

            encoder = OrdinalEncoder(
                handle_unknown="use_encoded_value",
                unknown_value=-1
            )

        else:

            encoder = OneHotEncoder(
                handle_unknown="ignore"
            )

        categorical_pipeline = Pipeline(
            steps=[
                (
                    "imputer",
                    categorical_imputer
                ),
                (
                    "encoder",
                    encoder
                )
            ]
        )

        transformers.append(
            ("categorical", categorical_pipeline, categorical_columns)
        )

    # ==========================================
    # COMBINE PREPROCESSING
    # ==========================================

    preprocessor = ColumnTransformer(
        transformers=transformers,
        remainder="drop"
    )

    # ==========================================
    # SELECT REGRESSION MODEL
    # ==========================================

    if model_type == "Random Forest":

        model = RandomForestRegressor(
            n_estimators=100,
            random_state=random_state
        )

    elif model_type == "Linear Regression":

        model = LinearRegression()

    else:

        raise ValueError("Invalid regression model selected.")

    # ==========================================
    # COMPLETE MACHINE LEARNING PIPELINE
    # ==========================================

    regression_pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model)
        ]
    )

    # ==========================================
    # SPLIT DATA
    # ==========================================

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state
    )

    if len(X_train) < 2 or len(X_test) < 2:
        raise ValueError(
            "The training or testing set is too small. "
            "Please use more dataset rows or adjust the test size."
        )

    # ==========================================
    # TRAIN MODEL
    # ==========================================

    try:

        regression_pipeline.fit(
            X_train,
            y_train
        )

    except Exception as error:

        raise ValueError(
            f"Regression training failed: {error}"
        )

    # ==========================================
    # GENERATE PREDICTIONS
    # ==========================================

    predictions = regression_pipeline.predict(X_test)

    # ==========================================
    # EVALUATION METRICS
    # ==========================================

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    mse = mean_squared_error(
        y_test,
        predictions
    )

    rmse = mse ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    # ==========================================
    # RETURN RESULTS
    # ==========================================

    return {
        "model": regression_pipeline,
        "model_type": model_type,
        "target_column": target_column,
        "feature_columns": feature_columns,

        "training_rows": len(X_train),
        "testing_rows": len(X_test),

        "removed_target_rows": removed_target_rows,
        "removed_missing_rows": removed_missing_rows,

        "mae": float(mae),
        "mse": float(mse),
        "rmse": float(rmse),
        "r2": float(r2),

        "actual_values": y_test.reset_index(drop=True),
        "predicted_values": pd.Series(predictions),

        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,

        "preprocessing_settings": {
            "numeric_imputation": numeric_imputation,
            "categorical_imputation": categorical_imputation,
            "scaling": scaling,
            "encoding": encoding
        }
    }