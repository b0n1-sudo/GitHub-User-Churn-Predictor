from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import joblib
import pandas as pd
from app.scraper import fetch_single_user
from app.features import generate_features
print("SCRAPER IMPORTED")

app = FastAPI()

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "model.pkl")

FEATURE_COLUMNS = [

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

class UserData(BaseModel):

    followers: int

    following: int

    public_repos: int

    public_gists: int

    days_since_last_activity: int

    account_age_days: int

    repos_per_year: float

    follower_ratio: float

    has_no_repos: int

    has_many_followers: int


@app.get("/health")

def health():

    return {

        "status": "ok"

    }


@app.post("/predict")

def predict(user: UserData):

    df = pd.DataFrame([{

        "followers":
            user.followers,

        "following":
            user.following,

        "public_repos":
            user.public_repos,

        "public_gists":
            user.public_gists,

        "days_since_last_activity":
            user.days_since_last_activity,

        "account_age_days":
            user.account_age_days,

        "repos_per_year":
            user.repos_per_year,

        "follower_ratio":
            user.follower_ratio,

        "has_no_repos":
            user.has_no_repos,

        "has_many_followers":
            user.has_many_followers
    }])

    prediction = model.predict(df)[0]

    probability = model.predict_proba(df)[0][1]

    return {

        "churned":

            bool(prediction),

        "churn_probability":

            float(probability)

    }
@app.get("/predict_user/{username}")

def predict_user(username: str):

    user = fetch_single_user(username)

    if user is None:

        return {

            "error":

                "GitHub user not found"

        }

    df = generate_features(user)

    X = df[FEATURE_COLUMNS]

    prediction = model.predict(X)[0]

    probability = model.predict_proba(X)[0][1]

    return {

        "username":

            username,

        "followers":

            int(user["followers"]),

        "public_repos":

            int(user["public_repos"]),

        "days_since_last_activity":

            int(df["days_since_last_activity"].iloc[0]),

        "churned":

            bool(prediction),

        "churn_probability":

            round(float(probability), 2)

    }