"""Home landing page for Retail Customer Segmentation."""

from __future__ import annotations

from pathlib import Path
import streamlit as st

from components.layout import render_feature_card, render_top_header


ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def render_home_page() -> None:
    """Render the Retail Customer Segmentation landing page."""
    render_top_header()

    # Hero Section
    with st.container(key="hero_section"):
        col_left, col_right = st.columns([1.35, 1.0], gap="large", vertical_alignment="center")

        with col_left:
            st.html(
                """
                <div class="hero-heading-row">
                    <span class="icon-svg hero-heading-icon"></span>
                    <h1 class="hero-title">
                        <span class="hero-title__primary">Retail Customer</span>
                        <span class="hero-title__secondary"> Segmentation</span>
                    </h1>
                </div>
                <p class="hero-subtitle">
                    A machine learning application to segment retail customers based on
                    demographic and spending behavior.
                </p>
                """
            )
            if st.button(
                "Get Started",
                key="get_started_btn",
                type="primary",
                icon=":material/arrow_forward:",
                icon_position="right",
            ):
                st.switch_page("views/predict.py")

        with col_right:
            hero_img = ASSETS_DIR / "hero_bags.svg"
            if hero_img.exists():
                st.image(str(hero_img), width="stretch")

    # Feature Cards Row
    card_col_1, card_col_2, card_col_3 = st.columns(3, gap="medium")

    with card_col_1:
        render_feature_card(
            key="feature_card_1",
            title="Customer Segmentation",
            description="Group customers with similar characteristics.",
            icon_class="feature-icon--users",
        )

    with card_col_2:
        render_feature_card(
            key="feature_card_2",
            title="ML Prediction",
            description="Predict the customer segment from input details.",
            icon_class="feature-icon--gear",
        )

    with card_col_3:
        render_feature_card(
            key="feature_card_3",
            title="Interactive Visualization",
            description="Explore customer clusters in 2D and 3D.",
            icon_class="feature-icon--cube",
        )


render_home_page()
