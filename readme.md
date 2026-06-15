# GitHub User Churn Predictor

A Machine Learning project that predicts whether a GitHub user is likely to become inactive (churn) based on activity and profile statistics obtained from the GitHub REST API.

---

## Objective

The goal of this project is to identify GitHub users that are likely to churn.

A user is considered **churned** if:

```python
days_since_last_activity > 180
```

meaning the user has been inactive for more than six months.

---

# Features

## Data Collection

- Collect user data using GitHub REST API
- Store raw data in CSV format
- Scrape real GitHub user information

---

## Feature Engineering

Generated features:

- followers
- following
- public_repos
- public_gists
- days_since_last_activity
- account_age_days
- account_age_years
- follower_ratio
- repos_per_year
- has_no_repos
- has_many_followers

---

## Feature Selection

Methods used:

- Correlation Matrix
- Variance Threshold
- Recursive Feature Elimination (RFE)
- Decision Tree Feature Importance
- Random Forest Feature Importance

---

## Exploratory Data Analysis (EDA)

The project includes a Jupyter Notebook with:

- Dataset information
- Statistical summary
- Churn distribution
- Correlation Matrix
- Variance Threshold
- Recursive Feature Elimination
- Decision Tree Feature Importance
- Random Forest Feature Importance
- Feature comparison
- Conclusions

Notebook:

```text
notebooks/eda_and_selection.ipynb
```

---

## Machine Learning

Model used:

- Random Forest Classifier

Training:

- Train/Test Split
- Feature Engineering
- Feature Selection

Model saved as:

```text
app/model.pkl
```

---

## Model Evaluation

Metrics:

- Accuracy
- Precision
- Recall
- F1-score
- ROC AUC
- Confusion Matrix
- ROC Curve
- Feature Importance

### Results

| Metric | Value |
|-------|------:|
| Accuracy | 1.00 |
| ROC AUC | 1.00 |

### Most Important Features

1. days_since_last_activity
2. repos_per_year
3. followers
4. public_repos

---

# REST API

The project exposes a REST API using FastAPI.

Swagger documentation:

```text
http://localhost:8000/docs
```

---

## Health Check

GET

```text
/health
```

Response:

```json
{
  "status": "ok"
}
```

---

## Predict Churn

POST

```text
/predict
```

Example request:

```json
{
  "followers":100,
  "following":50,
  "public_repos":20,
  "public_gists":5,
  "days_since_last_activity":250,
  "account_age_days":3000,
  "repos_per_year":2.4,
  "follower_ratio":1.96,
  "has_no_repos":0,
  "has_many_followers":1
}
```

Example response:

```json
{
  "churned": true,
  "churn_probability": 0.68
}
```

---

## Predict GitHub User Automatically

GET

```text
/predict_user/{username}
```

Example:

```text
http://localhost:8000/predict_user/torvalds
```

Response:

```json
{
  "username":"torvalds",
  "followers":307328,
  "public_repos":12,
  "days_since_last_activity":12,
  "churned":false,
  "churn_probability":0.04
}
```

---

# Frontend

The project includes an interactive frontend built with:

- HTML
- CSS
- JavaScript

Features:

- Modern dark theme inspired by GitHub
- Responsive design
- Search GitHub users by username
- Visual churn status badge
- Probability progress bar
- Real-time predictions using FastAPI

Run the frontend:

```text
frontend/index.html
```

Example:

- Enter a GitHub username
- Press **Predict**
- The application retrieves real GitHub data and predicts churn probability

Example output:

```text
@torvalds

Followers: 307328

Public repos: 12

Days since last activity: 12

Status: Active

Churn probability: 4%
```

You can also add a screenshot:

```markdown
![Frontend](frontend_screenshot.png)
```

---

# Docker

The entire application can be executed with Docker.

Build and start:

```bash
docker compose up --build
```

Stop:

```bash
docker compose down
```

---

# Project Structure

```text
churn predictor/

├── app/
│   ├── scraper.py
│   ├── features.py
│   ├── feature_selection.py
│   ├── model.py
│   ├── evaluation.py
│   ├── main.py
│   ├── model.pkl
│   └── __init__.py

├── data/
│   └── raw/
│       ├── github_users.csv
│       └── github_features.csv

├── notebooks/
│   └── eda_and_selection.ipynb

├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── favicon.png

├── correlation_matrix.png
├── confusion_matrix.png
├── roc_curve.png
├── decision_tree_importance.png
├── random_forest_importance.png
├── feature_importance.png
├── feature_comparison.csv

├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
└── .env
```

---

# Future Work

Possible improvements:

- Add repository activity statistics.
- Include contribution history.
- Increase dataset size.
- Deploy the frontend online.
- Add user authentication.
- Train models with larger datasets.

---

# Technologies Used

- Python 3.13
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Docker
- Matplotlib
- Seaborn
- Jupyter Notebook
- HTML
- CSS
- JavaScript
- GitHub REST API