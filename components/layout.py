"""Shared layout chrome and reusable UI building blocks."""

from __future__ import annotations

import streamlit as st


def render_top_header(app_title: str = "Retail Customer Segmentation") -> None:
    """Render the slim top header shared across all pages."""
    st.html(
        f"""
        <div class="slim-top-header">
            <span class="slim-top-header__title">{app_title}</span>
        </div>
        """
    )


def render_feature_card(
    key: str,
    title: str,
    description: str,
    icon_class: str,
) -> None:
    """Render a Soft Cream feature card inside a native Streamlit bordered container."""
    with st.container(key=key, border=True):
        st.html(
            f"""
            <div class="feature-card-inner">
                <div class="icon-svg feature-card-icon {icon_class}"></div>
                <h3 class="feature-card-title">{title}</h3>
                <p class="feature-card-desc">{description}</p>
            </div>
            """
        )


def render_phase_placeholder(
    page_title: str,
    subtitle: str,
    planned_summary: str,
    icon_class: str,
    home_page_path: str = "views/home.py",
) -> None:
    """Render a clean placeholder shell for pages not yet implemented."""
    st.html(
        f"""
        <div class="hero-heading-row" style="margin-bottom: 0.45rem;">
            <span class="icon-svg {icon_class}"></span>
            <h1 class="hero-title" style="font-size: 1.85rem;">
                <span class="hero-title__primary">{page_title}</span>
            </h1>
        </div>
        <p class="hero-subtitle" style="margin-bottom: 1.5rem;">{subtitle}</p>
        """
    )

    with st.container(key="shell_card", border=True):
        st.markdown(f"#### {page_title} — Planned Module")
        st.write(planned_summary)
        if st.button(
            "Back to Home",
            key="back_home_btn",
            icon=":material/arrow_back:",
        ):
            st.switch_page(home_page_path)
