import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    RocCurveDisplay,
    classification_report,
    accuracy_score,
    roc_auc_score
)

# -----------------------------
# Load dataset
# -----------------------------

df = pd.read_csv("data/raw/github_features.csv")

# Predictor variables

X = df.drop(
    columns=[
        "username",
        "created_at",
        "updated_at",
        "churned"
    ]
)

# Target variable

y = df["churned"]

# -----------------------------
# Train/Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42

)

# -----------------------------
# Create model
# -----------------------------

model = RandomForestClassifier(

    n_estimators=100,

    random_state=42

)

# -----------------------------
# Train model
# -----------------------------

model.fit(

    X_train,

    y_train

)

# -----------------------------
# Predictions
# -----------------------------

y_pred = model.predict(X_test)

y_prob = model.predict_proba(X_test)[:, 1]

# -----------------------------
# Metrics
# -----------------------------

print("\n=== MODEL EVALUATION ===")

print(

    f"Accuracy: {accuracy_score(y_test, y_pred):.2f}"

)

print(

    f"ROC AUC: {roc_auc_score(y_test, y_prob):.2f}"

)

print("\nClassification Report:\n")

print(

    classification_report(

        y_test,

        y_pred

    )

)

# -----------------------------
# Confusion Matrix
# -----------------------------

cm = confusion_matrix(

    y_test,

    y_pred

)

disp = ConfusionMatrixDisplay(

    confusion_matrix=cm

)

disp.plot()

plt.title(

    "Confusion Matrix"

)

plt.savefig(

    "confusion_matrix.png",

    dpi=300,

    bbox_inches="tight"

)

plt.show()

# -----------------------------
# ROC Curve
# -----------------------------

RocCurveDisplay.from_estimator(

    model,

    X_test,

    y_test

)

plt.title(

    "ROC Curve"

)

plt.savefig(

    "roc_curve.png",

    dpi=300,

    bbox_inches="tight"

)

plt.show()

# -----------------------------
# Feature Importance
# -----------------------------

print("\n=== FEATURE IMPORTANCE ===\n")

importance = pd.DataFrame({

    "Feature":

        X.columns,

    "Importance":

        model.feature_importances_

})

importance = importance.sort_values(

    by="Importance",

    ascending=False

)

print(importance)

# Plot feature importance

plt.figure(figsize=(10,6))

plt.barh(

    importance["Feature"],

    importance["Importance"]

)

plt.xlabel("Importance")

plt.title(

    "Random Forest Feature Importance"

)

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(

    "feature_importance.png",

    dpi=300,

    bbox_inches="tight"

)

plt.show()

print("\nGraphs saved!")

print("-> confusion_matrix.png")

print("-> roc_curve.png")

print("-> feature_importance.png")