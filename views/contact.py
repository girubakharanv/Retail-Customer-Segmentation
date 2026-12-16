"""Project Contact & Credits page."""

from __future__ import annotations

import streamlit as st

from components.layout import render_top_header


TECHNOLOGIES = [
    ("Python", "tech-icon--python"),
    ("Streamlit", "tech-icon--streamlit"),
    ("scikit-learn", "tech-icon--sklearn"),
    ("Pandas", "tech-icon--pandas"),
    ("NumPy", "tech-icon--numpy"),
    ("Plotly", "tech-icon--plotly"),
    ("Joblib", "tech-icon--joblib"),
]


def render_contact_page() -> None:
    """Render the Contact & Credits page matching the Warm Ivory & Forest Green reference."""
    render_top_header()

    st.html(
        """
        <div class="contact-hero-header">
            <div class="contact-hero-icon-wrap">
                <div class="contact-hero-icon-box">
                    <span class="icon-svg page-icon--mail"></span>
                </div>
                <span class="contact-hero-accent-bar"></span>
            </div>
            <div>
                <h1 class="contact-main-title">Project Contact &amp; Credits</h1>
                <p class="contact-main-subtitle">
                    Overview of the Retail Analytics project, technologies used, and developer contact details.
                </p>
            </div>
        </div>
        """
    )

    # Row 1: Project Overview & Technologies Used
    top_left, top_right = st.columns([1.12, 1.0], gap="medium")

    with top_left:
        with st.container(key="contact_overview_card", border=True):
            st.html(
                """
                <div class="contact-card-title-row">
                    <span class="contact-badge-square">
                        <span class="icon-svg contact-icon--info"></span>
                    </span>
                    <h2 class="contact-card-title">Project Overview</h2>
                </div>
                <p class="contact-project-name">Retail Customer Segmentation</p>
                <p class="contact-card-text">
                    A machine learning application that segments retail customers based on
                    demographic and spending behavior using clustering techniques.
                </p>
                """
            )

    with top_right:
        with st.container(key="contact_tech_card", border=True):
            badges_html = "".join(
                f'<span class="tech-badge">'
                f'<span class="icon-svg tech-icon {icon_cls}"></span>{name}</span>'
                for name, icon_cls in TECHNOLOGIES
            )
            st.html(
                f"""
                <div class="contact-card-title-row">
                    <span class="contact-badge-square">
                        <span class="icon-svg contact-icon--code"></span>
                    </span>
                    <h2 class="contact-card-title">Technologies Used</h2>
                </div>
                <p class="contact-tech-sub">End-to-end Python ML &amp; Streamlit UI stack.</p>
                <div class="tech-badge-grid">{badges_html}</div>
                """
            )

    # Row 2: Developer Information, GitHub, LinkedIn
    col_dev, col_gh, col_li = st.columns(3, gap="medium")

    with col_dev:
        with st.container(key="contact_dev_card", border=True):
            st.html(
                """
                <div class="contact-card-title-row">
                    <span class="contact-badge-square">
                        <span class="icon-svg contact-icon--dev"></span>
                    </span>
                    <h2 class="contact-card-title">Developer Information</h2>
                </div>
                <div class="contact-kv-list">
                    <div><span class="contact-kv-label">Name :</span> &nbsp;Girubakharan V</div>
                    <div><span class="contact-kv-label">Role :</span> &nbsp;B.Tech AI &amp; Data Science Student | Aspiring ML Engineer</div>
                    <div>
                        <span class="contact-kv-label">Email :</span> &nbsp;
                        <a class="contact-link" href="mailto:girubakharanv@gmail.com">girubakharanv@gmail.com</a>
                    </div>
                </div>
                """
            )

    with col_gh:
        with st.container(key="contact_github_card", border=True):
            st.html(
                """
                <div class="contact-card-title-row">
                    <span class="contact-badge-square contact-badge-square--slate">
                        <span class="icon-svg contact-icon--github"></span>
                    </span>
                    <h2 class="contact-card-title">GitHub</h2>
                </div>
                <div class="contact-kv-list">
                    <div>
                        <span class="contact-kv-label">Repository :</span><br>
                        <span class="icon-svg contact-icon--ext"></span>
                        <a class="contact-link"
                           href="https://github.com/girubakharanv/Retail-Customer-Segmentation"
                           target="_blank" rel="noopener noreferrer">
                            github.com/girubakharanv/Retail-Customer-Segmentation
                        </a>
                    </div>
                    <div><span class="contact-kv-label">Handle :</span> &nbsp;<span class="contact-link">@girubakharanv</span></div>
                </div>
                """
            )

    with col_li:
        with st.container(key="contact_linkedin_card", border=True):
            st.html(
                """
                <div class="contact-card-title-row">
                    <span class="contact-badge-square contact-badge-square--blue">
                        <span class="icon-svg contact-icon--linkedin"></span>
                    </span>
                    <h2 class="contact-card-title">LinkedIn</h2>
                </div>
                <div class="contact-kv-list">
                    <div>
                        <span class="contact-kv-label">Profile :</span><br>
                        <span class="icon-svg contact-icon--ext"></span>
                        <a class="contact-link"
                           href="https://www.linkedin.com/in/girubakharanv/"
                           target="_blank" rel="noopener noreferrer">
                            linkedin.com/in/girubakharanv/
                        </a>
                    </div>
                    <div>
                        <span class="contact-kv-label">Headline :</span><br>
                        B.Tech 3rd Year | Aspiring ML Engineer &amp; Data Science Enthusiast
                    </div>
                </div>
                """
            )

    st.html('<div class="contact-bottom-wave"></div>')


render_contact_page()
