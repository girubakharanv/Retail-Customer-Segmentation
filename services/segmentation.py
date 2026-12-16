"""Shared ML segmentation pipeline matching the original training notebook."""

from __future__ import annotations

import math
import warnings
from pathlib import Path
from typing import Any

import joblib
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder, StandardScaler
import streamlit as st


APP_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = APP_DIR / "kmeans_model.pkl"
DATA_PATH = APP_DIR / "store_customers.csv"

FEATURE_COLS = ["Gender", "Age", "Annual Income (k$)", "Spending Score (1-100)"]
NUMERIC_COLS = ["Age", "Annual Income (k$)", "Spending Score (1-100)"]
GENDER_UI_TO_MODEL = {"Male": "M", "Female": "F"}
GENDER_MODEL_TO_UI = {"M": "Male", "F": "Female"}

# Vivid high-contrast segment colors for dark-canvas 3D Plotly chart
CLUSTER_COLORS = {
    0: "#10B981",  # Emerald
    1: "#38BDF8",  # Sky Blue
    2: "#FACC15",  # Amber Gold
    3: "#A855F7",  # Violet
    4: "#F472B6",  # Pink
}


@st.cache_resource(show_spinner="Loading customer segmentation model...")
def load_segmentation_pipeline() -> dict[str, Any]:
    """Load dataset, fit exact notebook preprocessors, and load trained KMeans model."""
    df_raw = pd.read_csv(DATA_PATH)
    features_df = df_raw.drop(columns=["CustomerID"]).copy()

    num_imputer = SimpleImputer(strategy="median")
    features_df[NUMERIC_COLS] = num_imputer.fit_transform(features_df[NUMERIC_COLS])

    cat_imputer = SimpleImputer(strategy="most_frequent")
    features_df["Gender"] = cat_imputer.fit_transform(features_df[["Gender"]]).ravel()

    label_encoder = LabelEncoder()
    features_df["Gender"] = label_encoder.fit_transform(features_df["Gender"])

    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features_df[FEATURE_COLS])

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        kmeans = joblib.load(MODEL_PATH)

    labels = kmeans.predict(scaled_features)

    df_clustered = df_raw.copy()
    clean_gender = cat_imputer.transform(df_raw[["Gender"]]).ravel()
    df_clustered["Gender"] = [GENDER_MODEL_TO_UI.get(g, str(g)) for g in clean_gender]
    df_clustered[NUMERIC_COLS] = num_imputer.transform(df_raw[NUMERIC_COLS])
    df_clustered["Cluster"] = labels.astype(int)
    df_clustered["Segment"] = [f"Segment {int(c)}" for c in labels]

    return {
        "kmeans": kmeans,
        "num_imputer": num_imputer,
        "cat_imputer": cat_imputer,
        "label_encoder": label_encoder,
        "scaler": scaler,
        "df_clustered": df_clustered,
    }


def validate_customer_inputs(
    gender: str | None,
    age: float | int | None,
    annual_income: float | int | None,
    spending_score: float | int | None,
) -> tuple[bool, list[str]]:
    """Validate customer details before running model inference."""
    errors: list[str] = []

    if gender not in GENDER_UI_TO_MODEL:
        errors.append("Gender must be either 'Male' or 'Female'.")

    def _is_valid_number(val: Any) -> bool:
        return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(float(val))

    if not _is_valid_number(age) or not (18 <= float(age) <= 100):
        errors.append("Age must be a valid number between 18 and 100.")

    if not _is_valid_number(annual_income) or not (1 <= float(annual_income) <= 500):
        errors.append("Annual Income (in k$) must be between 1 and 500.")

    if not _is_valid_number(spending_score) or not (1 <= float(spending_score) <= 100):
        errors.append("Spending Score (1–100) must be between 1 and 100.")

    return (len(errors) == 0, errors)


def predict_customer_segment(
    bundle: dict[str, Any],
    gender: str,
    age: float | int,
    annual_income: float | int,
    spending_score: float | int,
) -> int:
    """Apply exact training preprocessing and predict cluster via trained KMeans."""
    is_valid, errors = validate_customer_inputs(gender, age, annual_income, spending_score)
    if not is_valid:
        raise ValueError(" ".join(errors))

    model_gender = GENDER_UI_TO_MODEL[gender]
    row = pd.DataFrame(
        [
            {
                "Gender": model_gender,
                "Age": float(age),
                "Annual Income (k$)": float(annual_income),
                "Spending Score (1-100)": float(spending_score),
            }
        ]
    )

    row["Gender"] = bundle["cat_imputer"].transform(row[["Gender"]]).ravel()
    row["Gender"] = bundle["label_encoder"].transform(row["Gender"])
    row[NUMERIC_COLS] = bundle["num_imputer"].transform(row[NUMERIC_COLS])
    row = row[FEATURE_COLS]

    scaled_input = bundle["scaler"].transform(row)
    return int(bundle["kmeans"].predict(scaled_input)[0])
