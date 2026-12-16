"""Entry point for the Retail Customer Segmentation multi-page Streamlit app."""

from __future__ import annotations

from pathlib import Path
import streamlit as st

from components.styles import inject_global_styles


APP_DIR = Path(__file__).resolve().parent
ASSETS_DIR = APP_DIR / "assets"

st.set_page_config(
    page_title="Retail Customer Segmentation",
    page_icon=":material/shopping_cart:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Brand logo in sidebar header (expanded: cart + Retail Analytics; collapsed: cart icon)
st.logo(
    image=str(ASSETS_DIR / "logo_full.svg"),
    size="large",
    icon_image=str(ASSETS_DIR / "logo_icon.svg"),
)

inject_global_styles()

home_page = st.Page(
    "views/home.py",
    title="Home",
    icon=":material/home:",
    default=True,
)
predict_page = st.Page(
    "views/predict.py",
    title="Predict Segment",
    icon=":material/bar_chart:",
    url_path="predict-segment",
)
visualization_page = st.Page(
    "views/visualization.py",
    title="Visualization",
    icon=":material/deployed_code:",
    url_path="visualization",
)
contact_page = st.Page(
    "views/contact.py",
    title="Contact & Credits",
    icon=":material/mail:",
    url_path="contact-credits",
)

navigation = st.navigation(
    [home_page, predict_page, visualization_page, contact_page],
    position="sidebar",
)
navigation.run()
