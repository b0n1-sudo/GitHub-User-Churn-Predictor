import pandas as pd


def generate_features(user):

    df = pd.DataFrame([user])

    df["created_at"] = pd.to_datetime(df["created_at"])

    df["updated_at"] = pd.to_datetime(df["updated_at"])

    today = pd.Timestamp.now(tz="UTC")


    df["days_since_last_activity"] = (
        today - df["updated_at"]
    ).dt.days


    df["account_age_days"] = (
        today - df["created_at"]
    ).dt.days


    df["account_age_years"] = (

        df["account_age_days"]

        / 365

    )


    df["follower_ratio"] = (

        df["followers"]

        /

        (df["following"] + 1)

    )


    df["repos_per_year"] = (

        df["public_repos"]

        /

        (df["account_age_years"] + 0.1)

    )


    df["has_no_repos"] = (

        df["public_repos"] == 0

    ).astype(int)


    df["has_many_followers"] = (

        df["followers"] > 100

    ).astype(int)


    return df



if __name__ == "__main__":

    df = pd.read_csv("../data/raw/github_users.csv")


    features = []

    for _, row in df.iterrows():

        feat = generate_features(row.to_dict())

        features.append(feat)


    df = pd.concat(features, ignore_index=True)


    df["churned"] = (

        df["days_since_last_activity"] > 180

    ).astype(int)


    df.to_csv(

        "../data/raw/github_features.csv",

        index=False

    )


    print(df.head())

    print("\nSaved!")

    print(

        df["churned"]

        .value_counts()

    )