import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import classification_report

from sklearn.feature_selection import SelectKBest

from sklearn.feature_selection import f_classif



df = pd.read_csv("../data/raw/github_features.csv")


features = [

    "followers",

    "following",

    "public_repos",

    "public_gists",

    "days_since_last_activity",

    "account_age_days",

    "repos_per_year",

    "follower_ratio",

    "has_no_repos",

    "has_many_followers"

]


X = df[features]

y = df["churned"]


# Filter Method

selector = SelectKBest(

    score_func=f_classif,

    k=5

)

selector.fit(X, y)

selected = X.columns[selector.get_support()]

print("\nTop features:")

print(selected)


# Train test split

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42,

    stratify=y

)


# Model

model = RandomForestClassifier(

    n_estimators=100,

    random_state=42,

    class_weight="balanced"

)


model.fit(

    X_train,

    y_train

)


predictions = model.predict(

    X_test

)


print(

    classification_report(

        y_test,

        predictions

    )

)


print("\nFeature importance:")


for name, importance in zip(

    X.columns,

    model.feature_importances_

):

    print(

        f"{name}: {importance:.4f}"

    )


joblib.dump(

    model,

    "model.pkl"

)

print("\nModel saved!")