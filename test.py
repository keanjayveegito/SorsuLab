import pandas as pd

from core.clustering import train_clustering


# Load the sample clustering dataset.
df = pd.read_csv("data/clustering_sample.csv")


# Select the features.
features = [
    "annual_spend_score",
    "engagement_score",
    "visits_per_month"
]


# Run clustering.
result = train_clustering(
    df=df,
    feature_columns=features,
    n_clusters=3,
    random_state=42
)


# Display results.
print("\nCLUSTERING RESULTS")
print("------------------")

print("Total Rows:", result["total_rows"])
print("Selected Features:", result["selected_features"])
print("Number of Clusters:", result["number_of_clusters"])

print("\nCluster Sizes:")
for cluster, count in result["cluster_counts"].items():
    print(f"{cluster}: {count}")

print("\nSilhouette Score:", result["silhouette_score"])
print("Inertia:", result["inertia"])

print("\nSample Assignments:")
print(
    result["results"][
        ["record_id", "Cluster"]
    ].head(10)
)