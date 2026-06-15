import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Cargar dataset
df = pd.read_csv("data/raw/github_features.csv")

# Eliminar columnas que no queremos analizar
X = df.drop(
    columns=[
        "username",
        "created_at",
        "updated_at",
        "churned"
    ]
)

# Correlation Matrix
corr = X.corr()

print(corr)

# Graficar heatmap
plt.figure(figsize=(12,8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Matrix")

plt.tight_layout()

plt.savefig("correlation_matrix.png")
plt.show()

from sklearn.feature_selection import VarianceThreshold

print("\n=== VARIANCE THRESHOLD ===")

selector = VarianceThreshold(threshold=0.01)

X_var = selector.fit_transform(X)

selected_features = X.columns[
    selector.get_support()
]

print("Selected features:")

for f in selected_features:

    print("-", f)

from sklearn.feature_selection import RFE
from sklearn.ensemble import RandomForestClassifier

print("\n=== RFE ===")

X = df.drop(
    columns=[
        "username",
        "created_at",
        "updated_at",
        "churned"
    ]
)

y = df["churned"]

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rfe = RFE(
    estimator=model,
    n_features_to_select=5
)

rfe.fit(X, y)

selected = X.columns[rfe.support_]

print("Top 5 selected features:")
print(selected)

from sklearn.tree import DecisionTreeClassifier

print("\n=== DECISION TREE IMPORTANCE ===")

dt = DecisionTreeClassifier(
    random_state=42
)

dt.fit(X, y)

importance = pd.DataFrame({

    "Feature": X.columns,

    "Importance": dt.feature_importances_

})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print(importance)

plt.figure(figsize=(10,6))

sns.barplot(

    data=importance,

    x="Importance",

    y="Feature"

)

plt.title("Decision Tree Feature Importance")

plt.tight_layout()

plt.savefig("decision_tree_importance.png")

plt.show()

print("\n=== RANDOM FOREST IMPORTANCE ===")

rf = RandomForestClassifier(

    n_estimators=100,

    random_state=42

)

rf.fit(X, y)

importance_rf = pd.DataFrame({

    "Feature": X.columns,

    "Importance": rf.feature_importances_

})

importance_rf = importance_rf.sort_values(

    by="Importance",

    ascending=False

)

print(importance_rf)

plt.figure(figsize=(10,6))

sns.barplot(

    data=importance_rf,

    x="Importance",

    y="Feature"

)

plt.title("Random Forest Feature Importance")

plt.tight_layout()

plt.savefig("random_forest_importance.png")

plt.show()

print("\n=== COMPARISON ===")

comparison = pd.DataFrame({

    "Feature": X.columns,

    "Variance": X.var().values,

    "DecisionTree": dt.feature_importances_,

    "RandomForest": rf.feature_importances_

})

comparison = comparison.merge(

    corr["days_since_last_activity"]
    .abs()
    .reset_index(),

    left_on="Feature",

    right_on="index"

)

comparison.rename(

    columns={

        "days_since_last_activity":

            "CorrelationWithActivity"

    },

    inplace=True

)

comparison.drop(

    columns=["index"],

    inplace=True

)

comparison = comparison.sort_values(

    by="RandomForest",

    ascending=False

)

print(comparison)

comparison.to_csv(

    "feature_comparison.csv",

    index=False

)

print("\nfeature_comparison.csv saved!")