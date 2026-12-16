"""Predict Segment page for customer cluster inference."""

from __future__ import annotations

import streamlit as st

from components.layout import render_top_header
from services.segmentation import (
    load_segmentation_pipeline,
    predict_customer_segment,
    validate_customer_inputs,
)


def render_predict_page() -> None:
    """Render the two-column Predict Segment interface."""
    render_top_header()

    bundle = load_segmentation_pipeline()
    df_clustered = bundle["df_clustered"]

    col_left, col_right = st.columns([1.05, 1.0], gap="large", vertical_alignment="top")

    with col_left:
        with st.container(key="predict_input_card", border=True):
            st.html(
                """
                <div class="card-section-header">
                    <span class="icon-svg page-icon--user"></span>
                    <h2>Enter Customer Details</h2>
                </div>
                """
            )

            gender = st.selectbox(
                "Gender",
                options=["Male", "Female"],
                index=0,
                key="predict_gender_input",
            )
            age = st.number_input(
                "Age",
                min_value=0,
                max_value=120,
                value=35,
                step=1,
                key="predict_age_input",
                help="Enter customer age between 18 and 100 years.",
            )
            annual_income = st.number_input(
                "Annual Income (in k$)",
                min_value=0.0,
                max_value=1000.0,
                value=80.0,
                step=1.0,
                format="%.1f",
                key="predict_income_input",
                help="Enter annual income in thousands of dollars (1 to 500 k$).",
            )
            spending_score = st.number_input(
                "Spending Score (1–100)",
                min_value=0,
                max_value=150,
                value=60,
                step=1,
                key="predict_spending_input",
                help="Enter spending score from 1 to 100.",
            )

            submitted = st.button(
                "Predict Segment",
                key="predict_submit_btn",
                type="primary",
                icon=":material/play_arrow:",
                use_container_width=True,
            )

            if submitted:
                is_valid, errors = validate_customer_inputs(
                    gender=gender,
                    age=age,
                    annual_income=annual_income,
                    spending_score=spending_score,
                )
                if not is_valid:
                    st.session_state.pop("prediction_result", None)
                    for err in errors:
                        st.error(err)
                else:
                    cluster_id = predict_customer_segment(
                        bundle=bundle,
                        gender=gender,
                        age=age,
                        annual_income=annual_income,
                        spending_score=spending_score,
                    )
                    cluster_subset = df_clustered[df_clustered["Cluster"] == cluster_id]
                    st.session_state["prediction_result"] = {
                        "cluster_id": cluster_id,
                        "gender": gender,
                        "age": int(age),
                        "annual_income": float(annual_income),
                        "spending_score": int(spending_score),
                        "cluster_size": int(len(cluster_subset)),
                        "avg_age": float(cluster_subset["Age"].mean()),
                        "avg_income": float(cluster_subset["Annual Income (k$)"].mean()),
                        "avg_spending": float(cluster_subset["Spending Score (1-100)"].mean()),
                    }

    with col_right:
        with st.container(key="predict_result_card", border=True):
            st.html(
                """
                <div class="card-section-header">
                    <span class="icon-svg page-icon--target"></span>
                    <h2>Prediction Result</h2>
                </div>
                """
            )

            result = st.session_state.get("prediction_result")
            if result is None:
                st.html(
                    """
                    <div class="result-placeholder-box">
                        Enter customer details on the left and click
                        <strong>Predict Segment</strong> to view the predicted customer cluster.
                    </div>
                    """
                )
            else:
                cluster_id = result["cluster_id"]
                st.html(
                    f"""
                    <p class="result-lead">The customer belongs to:</p>
                    <div class="result-segment-badge">
                        <span class="icon-svg badge-icon--users"></span>
                        <span>Segment {cluster_id}</span>
                    </div>
                    <div class="result-summary-card">
                        <strong>Submitted Profile:</strong>
                        {result["gender"]} &middot; Age {result["age"]} &middot;
                        ${result["annual_income"]:.1f}k Income &middot;
                        Spending Score {result["spending_score"]}<br>
                        <strong>Dataset Cluster {cluster_id} Stats:</strong>
                        {result["cluster_size"]} customers &middot;
                        Avg Age {result["avg_age"]:.1f} &middot;
                        Avg Income ${result["avg_income"]:.1f}k &middot;
                        Avg Score {result["avg_spending"]:.1f}
                    </div>
                    """
                )


render_predict_page()
