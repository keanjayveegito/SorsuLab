import pandas as pd
import numpy as np

from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    OneHotEncoder,
    OrdinalEncoder,
    StandardScaler,
    MinMaxScaler
)


def train_clustering(
    df,
    feature_columns,
    n_clusters=3,
    random_state=42,
    preprocessing_settings=None
):
    """
    Perform K-Means clustering using configurable preprocessing.

    Preprocessing is fitted on the selected clustering dataset.
    """

    # ==========================================
    # DATA VALIDATION
    # ==========================================

    if df is None or df.empty:
        raise ValueError("No dataset is available.")

    if not feature_columns:
        raise ValueError("Please select at least one feature.")

    if len(feature_columns) != len(set(feature_columns)):
        raise ValueError("Duplicate feature selections are not allowed.")

    if n_clusters < 2:
        raise ValueError("The number of clusters must be at least 2.")

    for column in feature_columns:
        if column not in df.columns:
            raise ValueError(
                f"The selected column '{column}' does not exist."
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
    # SELECT FEATURES
    # ==========================================

    data = df[feature_columns].copy()

    # Remove columns containing no usable values.
    all_missing_columns = data.columns[
        data.isna().all()
    ].tolist()

    if all_missing_columns:
        data = data.drop(
            columns=all_missing_columns
        )

    if data.empty or data.shape[1] == 0:
        raise ValueError(
            "The selected features contain no usable data."
        )

    # ==========================================
    # IDENTIFY FEATURE TYPES
    # ==========================================

    numeric_columns = data.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_columns = data.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    unsupported_columns = [
        column
        for column in data.columns
        if column not in numeric_columns
        and column not in categorical_columns
    ]

    if unsupported_columns:
        raise ValueError(
            "Unsupported feature types were selected: "
            + ", ".join(unsupported_columns)
            + ". Convert these columns before clustering."
        )

    if not numeric_columns and not categorical_columns:
        raise ValueError(
            "No usable numeric or categorical features were selected."
        )

    # ==========================================
    # HANDLE CATEGORICAL DROP ROWS
    # ==========================================

    original_rows = len(data)
    removed_missing_rows = 0

    if categorical_imputation == "Drop Rows" and categorical_columns:

        data = data.dropna(
            subset=categorical_columns
        )

        removed_missing_rows = original_rows - len(data)

    if len(data) <= n_clusters:
        raise ValueError(
            "There are not enough usable records for the selected "
            "number of clusters."
        )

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
    # TRANSFORM DATA
    # ==========================================

    try:

        processed_data = preprocessor.fit_transform(data)

    except Exception as error:

        raise ValueError(
            f"Data preprocessing failed: {error}"
        )

    if hasattr(processed_data, "toarray"):
        processed_data = processed_data.toarray()

    processed_data = np.asarray(
        processed_data,
        dtype=float
    )

    if not np.isfinite(processed_data).all():
        raise ValueError(
            "The processed dataset contains invalid numeric values."
        )

    if processed_data.shape[1] == 0:
        raise ValueError(
            "No usable features remain after preprocessing."
        )

    if processed_data.shape[0] <= n_clusters:
        raise ValueError(
            "There are not enough usable records for clustering."
        )

    # ==========================================
    # CHECK UNIQUE RECORDS
    # ==========================================

    unique_records = np.unique(
        processed_data,
        axis=0
    )

    if len(unique_records) < n_clusters:
        raise ValueError(
            "The selected features contain fewer unique records "
            "than the requested number of clusters."
        )

    # ==========================================
    # TRAIN K-MEANS
    # ==========================================

    model = KMeans(
        n_clusters=n_clusters,
        random_state=random_state,
        n_init=10
    )

    try:

        cluster_labels = model.fit_predict(
            processed_data
        )

    except Exception as error:

        raise ValueError(
            f"Clustering failed: {error}"
        )

    # ==========================================
    # CLUSTER DISTRIBUTION
    # ==========================================

    cluster_counts = pd.Series(
        cluster_labels
    ).value_counts().sort_index()

    cluster_counts.index = [
        f"Cluster {int(cluster) + 1}"
        for cluster in cluster_counts.index
    ]

    # ==========================================
    # SILHOUETTE SCORE
    # ==========================================

    unique_labels = np.unique(cluster_labels)

    silhouette = None

    if 2 <= len(unique_labels) < len(processed_data):

        silhouette = float(
            silhouette_score(
                processed_data,
                cluster_labels
            )
        )

    # ==========================================
    # PCA VISUALIZATION
    # ==========================================

    if processed_data.shape[1] >= 2:

        pca = PCA(
            n_components=2,
            random_state=random_state
        )

        coordinates = pca.fit_transform(
            processed_data
        )

    else:

        coordinates = np.column_stack(
            (
                processed_data[:, 0],
                np.zeros(processed_data.shape[0])
            )
        )

    # ==========================================
    # PREPARE RESULTS
    # ==========================================

    result_df = df.loc[data.index].copy()

    result_df["Cluster"] = [
        f"Cluster {int(label) + 1}"
        for label in cluster_labels
    ]

    result_df["Cluster_X"] = coordinates[:, 0]
    result_df["Cluster_Y"] = coordinates[:, 1]

    # ==========================================
    # RETURN RESULTS
    # ==========================================

    return {
        "model": model,
        "preprocessor": preprocessor,
        "results": result_df,

        "cluster_labels": cluster_labels,
        "cluster_counts": cluster_counts.to_dict(),

        "silhouette_score": silhouette,
        "inertia": float(model.inertia_),

        "total_rows": len(result_df),
        "total_features": len(feature_columns),

        "selected_features": feature_columns,
        "number_of_clusters": n_clusters,

        "processed_data": processed_data,

        "removed_missing_rows": removed_missing_rows,

        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,

        "preprocessing_settings": {
            "numeric_imputation": numeric_imputation,
            "categorical_imputation": categorical_imputation,
            "scaling": scaling,
            "encoding": encoding
        }
    }