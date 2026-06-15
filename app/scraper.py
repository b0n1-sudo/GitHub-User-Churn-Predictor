import requests
import pandas as pd
import os
import time

from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

TOKEN = os.getenv("GITHUB_TOKEN")

print("TOKEN:", TOKEN)

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

BASE_URL = "https://api.github.com/users"


def fetch_users(n_users=200):

    users = []

    since = 0

    while len(users) < n_users:

        response = requests.get(
            f"{BASE_URL}?since={since}&per_page=100",
            headers=headers
        )

        if response.status_code != 200:

            print(response.json())
            break

        batch = response.json()

        for user in batch:

            username = user["login"]

            user_response = requests.get(
                f"https://api.github.com/users/{username}",
                headers=headers
            )

            if user_response.status_code != 200:

                continue

            data = user_response.json()

            users.append({

                "username":
                    data.get("login"),

                "followers":
                    data.get("followers", 0),

                "following":
                    data.get("following", 0),

                "public_repos":
                    data.get("public_repos", 0),

                "public_gists":
                    data.get("public_gists", 0),

                "created_at":
                    data.get("created_at"),

                "updated_at":
                    data.get("updated_at")
            })

            print(
                f"{len(users)}/{n_users} -> {username}"
            )

            time.sleep(0.1)

            if len(users) >= n_users:

                break

        since = batch[-1]["id"]

    df = pd.DataFrame(users)

    df.to_csv(
        "../data/raw/github_users.csv",
        index=False
    )

    print("\nCSV saved!")

    return df

def fetch_single_user(username):

    response = requests.get(
        f"https://api.github.com/users/{username}",
        headers=headers
    )
    print(response.status_code)
    print(response.text)
    if response.status_code != 200:

        return None

    data = response.json()

    return {

        "username":
            data.get("login"),

        "followers":
            data.get("followers", 0),

        "following":
            data.get("following", 0),

        "public_repos":
            data.get("public_repos", 0),

        "public_gists":
            data.get("public_gists", 0),

        "created_at":
            data.get("created_at"),

        "updated_at":
            data.get("updated_at")
    }

if __name__ == "__main__":

    fetch_users(200)