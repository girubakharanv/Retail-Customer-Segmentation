"""Centralized styling and theme CSS for the Retail Customer Segmentation app."""

from __future__ import annotations

from pathlib import Path
import urllib.parse
import streamlit as st

_ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


# Palette constants
PRIMARY_GREEN = "#064E3B"
SECONDARY_GREEN = "#0B3D2E"
FRESH_GREEN = "#2E8B57"
WARM_IVORY = "#FAF7F0"
SOFT_CREAM = "#FFFDF8"
DARK_CHARCOAL = "#202820"
MUTED_TEXT = "#4A564B"
BORDER_SUBTLE = "#E4DFD3"


def _svg_data_uri(svg_markup: str) -> str:
    """Encode inline SVG into a CSS url(...) data URI."""
    encoded = urllib.parse.quote(svg_markup.strip(), safe="")
    return f'url("data:image/svg+xml,{encoded}")'


_SIDEBAR_WAVE_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 760" preserveAspectRatio="none">
      <rect width="260" height="760" fill="#064E3B"/>
      <path d="M0,210 C80,170 170,260 260,215 L260,760 L0,760 Z" fill="#0B3D2E" fill-opacity="0.48"/>
      <path d="M0,410 C95,355 185,465 260,405 L260,760 L0,760 Z" fill="#083628" fill-opacity="0.55"/>
      <path d="M0,580 C70,540 180,625 260,565 L260,760 L0,760 Z" fill="#0B3D2E" fill-opacity="0.65"/>
    </svg>
    """
)

_HERO_WAVE_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 220" preserveAspectRatio="none">
      <path d="M0,128 C230,72 430,175 690,118 C920,68 1070,142 1200,104 L1200,220 L0,220 Z" fill="#E6EFE3" fill-opacity="0.72"/>
      <path d="M0,164 C290,118 510,192 790,144 C980,112 1105,164 1200,138 L1200,220 L0,220 Z" fill="#DCE8D8" fill-opacity="0.82"/>
    </svg>
    """
)

_HERO_BAGS_SVG = _svg_data_uri((_ASSETS_DIR / "hero_bags.svg").read_text(encoding="utf-8"))

_RESULT_WAVE_BAG_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 220" preserveAspectRatio="xMaxYMax slice">
      <path d="M0,125 C120,90 240,160 420,110 L420,220 L0,220 Z" fill="#E4EFE1" fill-opacity="0.7"/>
      <path d="M0,165 C150,138 280,185 420,150 L420,220 L0,220 Z" fill="#D4E6D0" fill-opacity="0.82"/>
      <g transform="translate(316, 108)" fill="none">
        <path d="M22 24 C22 8, 48 8, 48 24" stroke="#1E7246" stroke-width="3.2" stroke-linecap="round"/>
        <polygon points="10,25 60,23 58,92 8,90" fill="#68A87A" fill-opacity="0.85"/>
        <polygon points="60,23 74,28 72,88 58,92" fill="#4E8D61" fill-opacity="0.85"/>
        <path d="M-2 78 C-10 66, -18 62, -24 62 C-18 74, -10 80, -2 78 Z" fill="#78B970"/>
      </g>
    </svg>
    """
)

_ICON_HERO_BAR_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none">
      <rect x="4" y="18" width="5.5" height="10" rx="1.5" fill="#2E8B57"/>
      <rect x="13" y="12" width="5.5" height="16" rx="1.5" fill="#1F7548"/>
      <rect x="22" y="5" width="5.5" height="23" rx="1.5" fill="#064E3B"/>
    </svg>
    """
)

_ICON_USERS_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#186642" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="14" cy="12" r="4.5"/>
      <path d="M5.5 28c0-4.4 3.8-7.5 8.5-7.5s8.5 3.1 8.5 7.5"/>
      <circle cx="25" cy="14" r="3.5"/>
      <path d="M23.5 21.2c3.8.5 6.8 3.2 6.8 6.8"/>
    </svg>
    """
)

_ICON_USERS_WHITE_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="14" cy="12" r="4.5"/>
      <path d="M5.5 28c0-4.4 3.8-7.5 8.5-7.5s8.5 3.1 8.5 7.5"/>
      <circle cx="25" cy="14" r="3.5"/>
      <path d="M23.5 21.2c3.8.5 6.8 3.2 6.8 6.8"/>
    </svg>
    """
)

_ICON_GEAR_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#186642" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="18" cy="18" r="5"/>
      <path d="M18 4.5v3.2M18 28.3v3.2M4.5 18h3.2M28.3 18h3.2M8.45 8.45l2.26 2.26M25.29 25.29l2.26 2.26M27.55 8.45l-2.26 2.26M10.71 25.29l-2.26 2.26"/>
      <circle cx="18" cy="18" r="9.5"/>
    </svg>
    """
)

_ICON_CUBE_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" fill="none" stroke="#186642" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
      <polygon points="18,4 30,10.5 30,25.5 18,32 6,25.5 6,10.5"/>
      <polyline points="6,10.5 18,17 30,10.5"/>
      <line x1="18" y1="17" x2="18" y2="32"/>
    </svg>
    """
)

_ICON_USER_OUTLINE_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="none" stroke="#064E3B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="14" cy="9.5" r="4.2"/>
      <path d="M5.5 23.5c0-4.2 3.8-7 8.5-7s8.5 2.8 8.5 7"/>
    </svg>
    """
)

_ICON_TARGET_CHECK_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="none" stroke="#064E3B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="14" cy="14" r="10"/>
      <circle cx="14" cy="14" r="5.5"/>
      <polyline points="11.5,14.2 13.4,16 17.5,11.8"/>
    </svg>
    """
)

_ICON_MAIL_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke="#064E3B" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
      <rect x="4" y="7" width="24" height="18" rx="2.5"/>
      <polyline points="4,8.5 16,17.5 28,8.5"/>
    </svg>
    """
)

_ICON_INFO_GREEN_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="none" stroke="#064E3B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="14" cy="14" r="9.5"/>
      <line x1="14" y1="13" x2="14" y2="18.5"/>
      <circle cx="14" cy="9.5" r="1" fill="#064E3B" stroke="none"/>
    </svg>
    """
)

_ICON_CODE_GREEN_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="none" stroke="#064E3B" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
      <polyline points="9,9.5 4.5,14 9,18.5"/>
      <polyline points="19,9.5 23.5,14 19,18.5"/>
      <line x1="15.8" y1="7.5" x2="12.2" y2="20.5"/>
    </svg>
    """
)

_ICON_DEV_GREEN_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 28" fill="#186642">
      <circle cx="14" cy="9.5" r="4.3"/>
      <path d="M5.5 23.5c0-4.4 3.8-7.2 8.5-7.2s8.5 2.8 8.5 7.2Z"/>
    </svg>
    """
)

_ICON_GITHUB_DARK_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="#1E293B">
      <path d="M12 1.5C6.2 1.5 1.5 6.2 1.5 12c0 4.65 3.01 8.59 7.18 9.98.52.1.72-.23.72-.5 0-.25-.01-1.08-.01-1.96-2.92.63-3.54-1.24-3.54-1.24-.48-1.21-1.17-1.53-1.17-1.53-.95-.65.07-.64.07-.64 1.05.07 1.61 1.08 1.61 1.08.94 1.61 2.46 1.14 3.06.87.09-.68.37-1.14.67-1.41-2.33-.27-4.78-1.17-4.78-5.19 0-1.15.41-2.08 1.08-2.82-.11-.27-.47-1.33.1-2.78 0 0 .88-.28 2.89 1.08A10.1 10.1 0 0 1 12 6.56c.89 0 1.79.12 2.63.36 2.01-1.36 2.89-1.08 2.89-1.08.57 1.45.21 2.51.1 2.78.67.74 1.08 1.67 1.08 2.82 0 4.03-2.46 4.92-4.8 5.18.38.33.72.97.72 1.96 0 1.42-.01 2.56-.01 2.91 0 .28.19.61.73.5A10.51 10.51 0 0 0 22.5 12C22.5 6.2 17.8 1.5 12 1.5Z"/>
    </svg>
    """
)

_ICON_LINKEDIN_BLUE_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none">
      <rect x="2" y="2" width="20" height="20" rx="3.5" fill="#0A66C2"/>
      <path d="M7.5 10.2v6.6M7.5 7.4v.1M11.2 16.8v-6.6m0 2.1c.4-1.3 1.4-2.1 2.8-2.1 1.7 0 2.7 1.1 2.7 3.1v3.5" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    """
)

_ICON_EXTERNAL_GREEN_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="none" stroke="#1F7A4C" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <path d="M11 3h6v6"/>
      <path d="M9 11L17 3"/>
      <path d="M15 11.5V15.5a1.5 1.5 0 0 1-1.5 1.5h-9A1.5 1.5 0 0 1 3 15.5v-9A1.5 1.5 0 0 1 4.5 5H8.5"/>
    </svg>
    """
)

_OVERVIEW_BAGS_BG_SVG = _svg_data_uri(
    """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 190" preserveAspectRatio="xMaxYMax slice">
      <circle cx="215" cy="145" r="128" fill="#E3EFE0" fill-opacity="0.72"/>
      <path d="M50,190 C110,150 185,175 260,135 L260,190 Z" fill="#D7E7D3" fill-opacity="0.75"/>
      <!-- Kraft Bag -->
      <g transform="translate(178, 42)" fill="none">
        <path d="M15 26 C15 6, 45 6, 45 26" stroke="#A67F4E" stroke-width="3.6" stroke-linecap="round"/>
        <polygon points="4,26 56,24 54,124 2,122" fill="#E2C39A"/>
        <polygon points="56,24 70,30 68,120 54,124" fill="#C49E6E"/>
      </g>
      <!-- Green Bag -->
      <g transform="translate(132, 86)" fill="none">
        <path d="M13 22 C13 6, 37 6, 37 22" stroke="#0B3D2E" stroke-width="3.2" stroke-linecap="round"/>
        <polygon points="2,22 48,20 46,84 0,82" fill="#1F7548"/>
        <polygon points="48,20 60,25 58,81 46,84" fill="#0B3D2E"/>
      </g>
    </svg>
    """
)

# Tech badge icons
_TECH_PYTHON_SVG = _svg_data_uri(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="#3776AB" d="M11.9 2C8.6 2 8.8 3.4 8.8 3.4v1.5h3.2v.5H6.6S4 5.1 4 8.5s2.2 3.3 2.2 3.3h1.3v-1.7s-.1-2.2 2.2-2.2h3.8s2.1 0 2.1-2V4.1S15.9 2 11.9 2Zm-1.7 1.3a.65.65 0 1 1 0 1.3.65.65 0 0 1 0-1.3Z"/><path fill="#FFD43B" d="M12.1 22c3.3 0 3.1-1.4 3.1-1.4v-1.5H12v-.5h5.4s2.6.3 2.6-3.1-2.2-3.3-2.2-3.3h-1.3v1.7s.1 2.2-2.2 2.2h-3.8s-2.1 0-2.1 2v1.8s-.3 2.1 3.7 2.1Zm1.7-1.3a.65.65 0 1 1 0-1.3.65.65 0 0 1 0 1.3Z"/></svg>"""
)
_TECH_STREAMLIT_SVG = _svg_data_uri(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill="#FF4B4B" d="M12 4.5 16 11l5-3-2.5 10.5H5.5L3 8l5 3 4-6.5Z"/><path fill="#BD4043" d="M5.5 18.5h13l-.6 2H6.1l-.6-2Z"/></svg>"""
)
_TECH_SKLEARN_SVG = _svg_data_uri(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><ellipse cx="13.5" cy="13" rx="7.5" ry="5.5" fill="#F7931E"/><ellipse cx="7.5" cy="11.5" rx="4.5" ry="3.5" fill="#3499CD"/><circle cx="13.5" cy="12.5" r="1.4" fill="#FFFFFF"/></svg>"""
)
_TECH_PANDAS_SVG = _svg_data_uri(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="6" y="4" width="2.8" height="7" rx="0.6" fill="#150458"/><rect x="6" y="13" width="2.8" height="7" rx="0.6" fill="#150458"/><rect x="10.6" y="8.5" width="2.8" height="3" rx="0.6" fill="#FFCA00"/><rect x="10.6" y="13" width="2.8" height="7" rx="0.6" fill="#150458"/><rect x="15.2" y="4" width="2.8" height="11" rx="0.6" fill="#150458"/><rect x="15.2" y="16.5" width="2.8" height="3.5" rx="0.6" fill="#E70488"/></svg>"""
)
_TECH_NUMPY_SVG = _svg_data_uri(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><polygon points="12,3 20,7.5 12,12 4,7.5" fill="#4DABCF"/><polygon points="4,7.5 12,12 12,21 4,16.5" fill="#4D77CF"/><polygon points="20,7.5 12,12 12,21 20,16.5" fill="#2A4D8F"/></svg>"""
)
_TECH_PLOTLY_SVG = _svg_data_uri(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect x="4" y="12" width="3" height="8" rx="1" fill="#3F4F75"/><rect x="8.5" y="7" width="3" height="13" rx="1" fill="#636EFA"/><rect x="13" y="10" width="3" height="10" rx="1" fill="#3F4F75"/><rect x="17.5" y="5" width="3" height="15" rx="1" fill="#636EFA"/></svg>"""
)
_TECH_JOBLIB_SVG = _svg_data_uri(
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#186642" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 20 7.5v9L12 21 4 16.5v-9L12 3Z"/><path d="M12 12 20 7.5M12 12v9M12 12 4 7.5"/></svg>"""
)


def inject_global_styles() -> None:
    """Inject consistent Warm Ivory & Deep Forest Green styling across all pages."""
    st.html(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
        """
    )

    css = f"""
    <style>
    /* ======================================================================
       Base Typography & Canvas
       ====================================================================== */
    html, body, .stApp, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        color: {DARK_CHARCOAL};
    }}

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {{
        background-color: {WARM_IVORY} !important;
    }}

    /* Keep stHeader & stToolbar transparent/zero-height and clipped so stExpandSidebarButton
       (position: fixed) stays visible while no header/toolbar items can leak below y=0 */
    header[data-testid="stHeader"] {{
        background: transparent !important;
        height: 0 !important;
        min-height: 0 !important;
        max-height: 0 !important;
        overflow: hidden !important;
        z-index: 999990 !important;
    }}

    [data-testid="stToolbar"] {{
        background: transparent !important;
        height: 0 !important;
        min-height: 0 !important;
        max-height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
        border: none !important;
        overflow: hidden !important;
    }}

    [data-testid="stToolbar"] [data-testid="stLogo"],
    [data-testid="stHeaderLogo"],
    [data-testid="stHeaderActionElements"],
    [data-testid="stToolbarActions"],
    .stToolbarActions,
    [data-testid="stToolbarActionButton"],
    [data-testid="stToolbarActionButtonIcon"],
    [data-testid="stToolbarActionButtonLabel"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="stMainMenu"],
    [data-testid="stAppDeployButton"],
    #MainMenu,
    footer {{
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }}

    header[data-testid="stHeader"]:not(:has([data-testid="stExpandSidebarButton"])),
    [data-testid="stToolbar"]:not(:has([data-testid="stExpandSidebarButton"])),
    [data-testid="stToolbar"] > div > div:not(:has([data-testid="stExpandSidebarButton"])) {{
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }}

    /* Hide the fullscreen / image-viewing toolbar button on st.image blocks */
    [data-testid="stImage"] [data-testid="stElementToolbar"],
    [data-testid="stImage"] button[aria-label="Fullscreen"],
    [data-testid="stImage"] button[title="View fullscreen"],
    [data-testid="StyledFullScreenButton"] {{
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }}

    [data-testid="stFullScreenFrame"]:has([data-testid="stImage"]) [data-testid="stElementToolbar"],
    [data-testid="stElementContainer"]:has([data-testid="stImage"]) [data-testid="stElementToolbar"] {{
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }}

    [data-testid="stMainBlockContainer"] {{
        padding-top: 0.75rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 2.4rem !important;
        padding-right: 2.4rem !important;
        max-width: 1220px !important;
    }}

    /* ======================================================================
       Sidebar Shell & Organic Deep Forest Green Theme
       ====================================================================== */
    [data-testid="stSidebar"] {{
        background-color: {PRIMARY_GREEN} !important;
        background-image: {_SIDEBAR_WAVE_SVG} !important;
        background-size: cover !important;
        background-position: center bottom !important;
        background-repeat: no-repeat !important;
        border-right: 1px solid rgba(255, 255, 255, 0.1) !important;
        overflow: visible !important;
        box-shadow: 2px 0 14px rgba(6, 78, 59, 0.12) !important;
        transition: width 0.24s ease, min-width 0.24s ease, max-width 0.24s ease !important;
    }}

    [data-testid="stSidebar"][aria-expanded="true"] {{
        width: 245px !important;
        min-width: 245px !important;
        max-width: 245px !important;
        transform: none !important;
    }}

    /* Collapsed state: keep sleek icon-only rail instead of hiding offscreen */
    [data-testid="stSidebar"][aria-expanded="false"] {{
        width: 78px !important;
        min-width: 78px !important;
        max-width: 78px !important;
        transform: none !important;
        margin-left: 0 !important;
    }}

    [data-testid="stSidebar"][aria-expanded="false"] > div:last-child {{
        display: none !important;
    }}

    [data-testid="stSidebarContent"] {{
        overflow: visible !important;
        padding-left: 0.85rem !important;
        padding-right: 0.85rem !important;
    }}

    [data-testid="stSidebar"][aria-expanded="false"] [data-testid="stSidebarContent"] {{
        padding-left: 0.45rem !important;
        padding-right: 0.45rem !important;
    }}

    [data-testid="stSidebarHeader"] {{
        height: auto !important;
        min-height: 0 !important;
        padding: 1.15rem 0.4rem 0.9rem 0.4rem !important;
        margin-bottom: 0.85rem !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.16) !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        position: relative !important;
        overflow: visible !important;
    }}

    [data-testid="stSidebarLogo"] {{
        height: auto !important;
        max-height: 76px !important;
        width: auto !important;
        max-width: 175px !important;
        margin: 0 auto !important;
        display: block !important;
        pointer-events: auto !important;
    }}

    [data-testid="stSidebar"][aria-expanded="false"] [data-testid="stSidebarLogo"] {{
        max-width: 38px !important;
        max-height: 36px !important;
    }}

    /* ======================================================================
       Circular Sidebar Toggle Button (Expanded + Collapsed)
       ====================================================================== */
    [data-testid="stSidebarCollapseButton"] {{
        visibility: visible !important;
        opacity: 1 !important;
        display: flex !important;
        position: absolute !important;
        top: 14px !important;
        right: -31px !important;
        z-index: 1000010 !important;
        margin: 0 !important;
    }}

    [data-testid="stSidebar"][aria-expanded="false"] [data-testid="stSidebarCollapseButton"] {{
        display: none !important;
    }}

    [data-testid="stExpandSidebarButton"] {{
        visibility: visible !important;
        opacity: 1 !important;
        display: flex !important;
        position: fixed !important;
        top: 14px !important;
        left: 60px !important;
        z-index: 1000010 !important;
        margin: 0 !important;
    }}

    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stExpandSidebarButton"] {{
        width: 36px !important;
        height: 36px !important;
        min-width: 36px !important;
        min-height: 36px !important;
        padding: 0 !important;
        border-radius: 50% !important;
        background-color: #146B49 !important;
        border: 2.5px solid {WARM_IVORY} !important;
        box-shadow: 0 3px 10px rgba(6, 78, 59, 0.26) !important;
        color: #FFFFFF !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        cursor: pointer !important;
        transition: background-color 0.18s ease, transform 0.18s ease !important;
    }}

    [data-testid="stSidebarCollapseButton"] button:hover,
    [data-testid="stExpandSidebarButton"]:hover {{
        background-color: {FRESH_GREEN} !important;
        transform: scale(1.05) !important;
    }}

    [data-testid="stSidebarCollapseButton"] span,
    [data-testid="stSidebarCollapseButton"] svg,
    [data-testid="stExpandSidebarButton"] span,
    [data-testid="stExpandSidebarButton"] svg {{
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
        font-size: 1.2rem !important;
        line-height: 1 !important;
    }}

    /* ======================================================================
       Sidebar Navigation Links
       ====================================================================== */
    [data-testid="stSidebarNav"] {{
        padding: 0 !important;
    }}

    [data-testid="stSidebarNavItems"] {{
        display: flex !important;
        flex-direction: column !important;
        gap: 0.35rem !important;
        padding: 0 !important;
    }}

    [data-testid="stSidebarNavLinkContainer"] {{
        margin: 0 !important;
    }}

    [data-testid="stSidebarNavLink"] {{
        display: flex !important;
        align-items: center !important;
        gap: 0.7rem !important;
        padding: 0.65rem 0.85rem !important;
        border-radius: 6px !important;
        border-left: 3px solid transparent !important;
        color: rgba(255, 255, 255, 0.88) !important;
        font-size: 0.92rem !important;
        font-weight: 500 !important;
        text-decoration: none !important;
        transition: background-color 0.18s ease, color 0.18s ease, border-color 0.18s ease !important;
    }}

    [data-testid="stSidebarNavLink"]:hover {{
        background-color: rgba(46, 139, 87, 0.34) !important;
        color: #FFFFFF !important;
    }}

    [data-testid="stSidebarNavLink"][aria-current="page"] {{
        background-color: {FRESH_GREEN} !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        border-left: 3px solid #A7F3D0 !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.14) !important;
    }}

    [data-testid="stSidebarNavLink"] span,
    [data-testid="stSidebarNavLink"] p {{
        color: inherit !important;
    }}

    [data-testid="stSidebar"][aria-expanded="false"] [data-testid="stSidebarNavLink"] {{
        justify-content: center !important;
        padding: 0.7rem 0.25rem !important;
        border-left: none !important;
        gap: 0 !important;
    }}

    [data-testid="stSidebar"][aria-expanded="false"] [data-testid="stSidebarNavLink"] > :nth-child(2) {{
        display: none !important;
    }}

    [data-testid="stSidebar"][aria-expanded="false"] [data-testid="stSidebarNavLink"][aria-current="page"] {{
        border-left: none !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.18) !important;
    }}

    /* ======================================================================
       Slim Top Header
       ====================================================================== */
    .slim-top-header {{
        display: flex;
        align-items: center;
        justify-content: flex-end;
        padding: 0.35rem 0 0.7rem 0;
        margin-bottom: 1.35rem;
        border-bottom: 1px solid {BORDER_SUBTLE};
    }}

    .slim-top-header__title {{
        font-size: 0.88rem;
        font-weight: 600;
        color: {PRIMARY_GREEN};
        letter-spacing: 0.01em;
    }}

    /* ======================================================================
       CSS-Backed Vector Icons (Immune to st.html SVG Sanitization)
       ====================================================================== */
    .icon-svg {{
        display: inline-block;
        background-repeat: no-repeat;
        background-position: center;
        background-size: contain;
        flex-shrink: 0;
    }}

    .hero-heading-icon {{
        width: 34px;
        height: 34px;
        background-image: {_ICON_HERO_BAR_SVG};
    }}

    .feature-card-icon {{
        width: 40px;
        height: 40px;
        margin-bottom: 0.35rem;
    }}

    .feature-icon--users {{
        background-image: {_ICON_USERS_SVG};
    }}

    .feature-icon--gear {{
        background-image: {_ICON_GEAR_SVG};
    }}

    .feature-icon--cube {{
        background-image: {_ICON_CUBE_SVG};
    }}

    .page-icon--user {{
        width: 28px;
        height: 28px;
        background-image: {_ICON_USER_OUTLINE_SVG};
    }}

    .page-icon--target {{
        width: 28px;
        height: 28px;
        background-image: {_ICON_TARGET_CHECK_SVG};
    }}

    .page-icon--cube {{
        width: 30px;
        height: 30px;
        background-image: {_ICON_CUBE_SVG};
    }}

    .page-icon--mail {{
        width: 28px;
        height: 28px;
        background-image: {_ICON_MAIL_SVG};
    }}

    .contact-icon--info {{
        width: 22px;
        height: 22px;
        background-image: {_ICON_INFO_GREEN_SVG};
    }}

    .contact-icon--code {{
        width: 22px;
        height: 22px;
        background-image: {_ICON_CODE_GREEN_SVG};
    }}

    .contact-icon--dev {{
        width: 22px;
        height: 22px;
        background-image: {_ICON_DEV_GREEN_SVG};
    }}

    .contact-icon--github {{
        width: 22px;
        height: 22px;
        background-image: {_ICON_GITHUB_DARK_SVG};
    }}

    .contact-icon--linkedin {{
        width: 22px;
        height: 22px;
        background-image: {_ICON_LINKEDIN_BLUE_SVG};
    }}

    .contact-icon--ext {{
        width: 15px;
        height: 15px;
        background-image: {_ICON_EXTERNAL_GREEN_SVG};
        vertical-align: -2px;
        margin-right: 4px;
    }}

    .tech-icon {{
        width: 18px;
        height: 18px;
    }}

    .tech-icon--python {{ background-image: {_TECH_PYTHON_SVG}; }}
    .tech-icon--streamlit {{ background-image: {_TECH_STREAMLIT_SVG}; }}
    .tech-icon--sklearn {{ background-image: {_TECH_SKLEARN_SVG}; }}
    .tech-icon--pandas {{ background-image: {_TECH_PANDAS_SVG}; }}
    .tech-icon--numpy {{ background-image: {_TECH_NUMPY_SVG}; }}
    .tech-icon--plotly {{ background-image: {_TECH_PLOTLY_SVG}; }}
    .tech-icon--joblib {{ background-image: {_TECH_JOBLIB_SVG}; }}

    .badge-icon--users {{
        width: 26px;
        height: 26px;
        background-image: {_ICON_USERS_WHITE_SVG};
    }}

    /* ======================================================================
       Home Page Hero Section
       ====================================================================== */
    .st-key-hero_section {{
        background-color: transparent !important;
        background-image: {_HERO_WAVE_SVG} !important;
        background-repeat: no-repeat !important;
        background-position: bottom center !important;
        background-size: 100% 135px !important;
        border-radius: 10px !important;
        padding: 1.25rem 1.5rem 2.1rem 1.5rem !important;
        margin-bottom: 1.65rem !important;
    }}

    .hero-heading-row {{
        display: flex;
        align-items: center;
        gap: 0.7rem;
        margin-bottom: 0.7rem;
    }}

    .hero-title {{
        margin: 0 !important;
        padding: 0 !important;
        font-size: clamp(1.7rem, 2.8vw, 2.3rem) !important;
        font-weight: 700 !important;
        line-height: 1.18 !important;
        letter-spacing: -0.02em !important;
    }}

    .hero-title__primary {{
        color: {PRIMARY_GREEN};
    }}

    .hero-title__secondary {{
        color: {DARK_CHARCOAL};
    }}

    .hero-subtitle {{
        color: {MUTED_TEXT};
        font-size: 1.02rem;
        line-height: 1.55;
        max-width: 530px;
        margin: 0 0 1.45rem 0;
        font-weight: 400;
    }}

    .hero-bags-illustration {{
        width: 100%;
        aspect-ratio: 380 / 260;
        background-image: {_HERO_BAGS_SVG};
        background-repeat: no-repeat;
        background-position: center;
        background-size: contain;
    }}

    /* Prominent Green Buttons */
    .st-key-get_started_btn button,
    .st-key-predict_submit_btn button {{
        background-color: #125E3D !important;
        color: #FFFFFF !important;
        border: 1px solid {SECONDARY_GREEN} !important;
        border-radius: 7px !important;
        padding: 0.62rem 1.45rem !important;
        font-size: 0.96rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.01em !important;
        box-shadow: 0 4px 12px rgba(6, 78, 59, 0.2) !important;
        transition: background-color 0.18s ease, transform 0.18s ease, box-shadow 0.18s ease !important;
    }}

    .st-key-get_started_btn button:hover,
    .st-key-predict_submit_btn button:hover {{
        background-color: {SECONDARY_GREEN} !important;
        border-color: {SECONDARY_GREEN} !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 16px rgba(6, 78, 59, 0.25) !important;
    }}

    .st-key-get_started_btn button span,
    .st-key-get_started_btn button p,
    .st-key-predict_submit_btn button span,
    .st-key-predict_submit_btn button p {{
        color: #FFFFFF !important;
    }}

    /* ======================================================================
       Feature Cards & Soft Cream Card Surfaces
       ====================================================================== */
    .st-key-feature_card_1,
    .st-key-feature_card_2,
    .st-key-feature_card_3,
    .st-key-shell_card,
    .st-key-predict_input_card {{
        background-color: {SOFT_CREAM} !important;
        border: 1px solid {BORDER_SUBTLE} !important;
        border-radius: 10px !important;
        padding: 1.45rem 1.35rem !important;
        box-shadow: 0 4px 14px rgba(11, 61, 46, 0.055) !important;
        transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
    }}

    .st-key-feature_card_1,
    .st-key-feature_card_2,
    .st-key-feature_card_3 {{
        min-height: 185px !important;
        height: 100% !important;
    }}

    .st-key-feature_card_1:hover,
    .st-key-feature_card_2:hover,
    .st-key-feature_card_3:hover {{
        border-color: rgba(46, 139, 87, 0.42) !important;
        box-shadow: 0 6px 18px rgba(11, 61, 46, 0.09) !important;
    }}

    .feature-card-inner {{
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        gap: 0.42rem;
    }}

    .feature-card-title {{
        margin: 0;
        font-size: 1.07rem;
        font-weight: 700;
        color: {DARK_CHARCOAL};
        line-height: 1.3;
    }}

    .feature-card-desc {{
        margin: 0;
        font-size: 0.92rem;
        color: {MUTED_TEXT};
        line-height: 1.5;
    }}

    /* ======================================================================
       Predict Segment Page Styling
       ====================================================================== */
    .card-section-header {{
        display: flex;
        align-items: center;
        gap: 0.55rem;
        margin-bottom: 0.9rem;
    }}

    .card-section-header h2 {{
        margin: 0 !important;
        padding: 0 !important;
        font-size: 1.25rem !important;
        font-weight: 700 !important;
        color: {DARK_CHARCOAL} !important;
    }}

    /* Clean light input fields inside Predict card */
    .st-key-predict_input_card [data-baseweb="select"] > div,
    .st-key-predict_input_card [data-baseweb="input"] > div,
    .st-key-predict_input_card input {{
        background-color: #FFFFFF !important;
        color: {DARK_CHARCOAL} !important;
        border-color: #DCD6C8 !important;
        border-radius: 6px !important;
    }}

    .st-key-predict_input_card label p {{
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        color: {DARK_CHARCOAL} !important;
    }}

    /* Result Panel with subtle sage wave & shopping bag accent */
    .st-key-predict_result_card {{
        background-color: {SOFT_CREAM} !important;
        background-image: {_RESULT_WAVE_BAG_SVG} !important;
        background-repeat: no-repeat !important;
        background-position: right bottom !important;
        background-size: 100% 190px !important;
        border: 1px solid {BORDER_SUBTLE} !important;
        border-radius: 10px !important;
        padding: 1.6rem 1.5rem 2.2rem 1.5rem !important;
        min-height: 360px !important;
        box-shadow: 0 4px 14px rgba(11, 61, 46, 0.055) !important;
    }}

    .result-placeholder-box {{
        margin-top: 1.15rem;
        padding: 1.1rem 1.2rem;
        background-color: rgba(255, 253, 248, 0.92);
        border: 1px dashed #C7D3C5;
        border-radius: 8px;
        color: {MUTED_TEXT};
        font-size: 0.95rem;
        line-height: 1.55;
        max-width: 390px;
    }}

    .result-lead {{
        margin: 0.9rem 0 0.85rem 0;
        font-size: 1.02rem;
        color: {DARK_CHARCOAL};
        font-weight: 500;
    }}

    .result-segment-badge {{
        display: inline-flex;
        align-items: center;
        gap: 0.75rem;
        background-color: {FRESH_GREEN};
        color: #FFFFFF;
        padding: 0.78rem 1.65rem;
        border-radius: 8px;
        font-size: 1.45rem;
        font-weight: 700;
        letter-spacing: 0.01em;
        box-shadow: 0 6px 16px rgba(46, 139, 87, 0.28);
        border: 1px solid #247247;
    }}

    .result-summary-card {{
        margin-top: 1.35rem;
        padding: 0.85rem 1rem;
        background-color: rgba(255, 253, 248, 0.92);
        border: 1px solid {BORDER_SUBTLE};
        border-radius: 8px;
        max-width: 380px;
        font-size: 0.88rem;
        color: {MUTED_TEXT};
        line-height: 1.55;
    }}

    .result-summary-card strong {{
        color: {DARK_CHARCOAL};
    }}

    /* ======================================================================
       Visualization Page Styling
       ====================================================================== */
    .viz-heading-row {{
        display: flex;
        align-items: center;
        gap: 0.65rem;
        margin-bottom: 1rem;
    }}

    .viz-heading-row h1 {{
        margin: 0 !important;
        padding: 0 !important;
        font-size: clamp(1.45rem, 2.3vw, 1.85rem) !important;
        font-weight: 700 !important;
        color: {DARK_CHARCOAL} !important;
        letter-spacing: -0.015em !important;
    }}

    .st-key-viz_chart_card {{
        background-color: #0E1722 !important;
        border: 1px solid #1E2C3A !important;
        border-radius: 10px !important;
        padding: 0.75rem 0.75rem 0.35rem 0.75rem !important;
        box-shadow: 0 8px 22px rgba(14, 23, 34, 0.16) !important;
    }}

    /* ======================================================================
       Contact & Credits Page (Warm Ivory & Forest Green Reference Theme)
       ====================================================================== */
    .contact-hero-header {{
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1.35rem;
    }}

    .contact-hero-icon-wrap {{
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 0.45rem;
        flex-shrink: 0;
    }}

    .contact-hero-icon-box {{
        width: 50px;
        height: 50px;
        border-radius: 10px;
        background-color: #DFF0E0;
        border: 1px solid #C8E2CA;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 2px 8px rgba(6, 78, 59, 0.08);
    }}

    .contact-hero-accent-bar {{
        width: 46px;
        height: 3px;
        border-radius: 99px;
        background-color: #1F7A4C;
    }}

    .contact-main-title {{
        margin: 0 !important;
        padding: 0 !important;
        font-size: clamp(1.55rem, 2.5vw, 2.05rem) !important;
        font-weight: 700 !important;
        color: {SECONDARY_GREEN} !important;
        letter-spacing: -0.02em !important;
        line-height: 1.2 !important;
    }}

    .contact-main-subtitle {{
        margin: 0.25rem 0 0 0;
        font-size: 0.96rem;
        color: {MUTED_TEXT};
        line-height: 1.45;
    }}

    .st-key-contact_overview_card,
    .st-key-contact_tech_card,
    .st-key-contact_dev_card,
    .st-key-contact_github_card,
    .st-key-contact_linkedin_card {{
        background-color: {SOFT_CREAM} !important;
        border: 1px solid {BORDER_SUBTLE} !important;
        border-radius: 10px !important;
        padding: 1.25rem 1.35rem !important;
        box-shadow: 0 4px 14px rgba(11, 61, 46, 0.055) !important;
        height: 100% !important;
        transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
    }}

    .st-key-contact_overview_card {{
        background-image: {_OVERVIEW_BAGS_BG_SVG} !important;
        background-repeat: no-repeat !important;
        background-position: right bottom !important;
        background-size: 215px auto !important;
        min-height: 215px !important;
    }}

    .st-key-contact_tech_card {{
        min-height: 215px !important;
    }}

    .st-key-contact_dev_card,
    .st-key-contact_github_card,
    .st-key-contact_linkedin_card {{
        min-height: 195px !important;
    }}

    .st-key-contact_overview_card:hover,
    .st-key-contact_tech_card:hover,
    .st-key-contact_dev_card:hover,
    .st-key-contact_github_card:hover,
    .st-key-contact_linkedin_card:hover {{
        border-color: rgba(46, 139, 87, 0.42) !important;
        box-shadow: 0 6px 18px rgba(11, 61, 46, 0.09) !important;
    }}

    .contact-card-title-row {{
        display: flex;
        align-items: center;
        gap: 0.65rem;
        margin-bottom: 0.75rem;
    }}

    .contact-badge-square {{
        width: 34px;
        height: 34px;
        border-radius: 7px;
        background-color: #E2F1E3;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }}

    .contact-badge-square--slate {{
        background-color: #E9EEF3;
    }}

    .contact-badge-square--blue {{
        background-color: #E3EFFA;
    }}

    .contact-card-title {{
        margin: 0;
        font-size: 1.08rem;
        font-weight: 700;
        color: {DARK_CHARCOAL};
    }}

    .contact-project-name {{
        margin: 0 0 0.42rem 0;
        font-size: 0.98rem;
        font-weight: 700;
        color: {DARK_CHARCOAL};
    }}

    .contact-card-text {{
        margin: 0;
        font-size: 0.9rem;
        color: {MUTED_TEXT};
        line-height: 1.52;
        max-width: 72%;
    }}

    .contact-tech-sub {{
        margin: 0 0 0.9rem 0;
        font-size: 0.88rem;
        color: {MUTED_TEXT};
    }}

    .tech-badge-grid {{
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
    }}

    .tech-badge {{
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.42rem 0.82rem;
        border-radius: 7px;
        font-size: 0.85rem;
        font-weight: 600;
        color: {DARK_CHARCOAL};
        background-color: #FFFFFF;
        border: 1px solid #E3DFD4;
        box-shadow: 0 2px 6px rgba(11, 61, 46, 0.04);
    }}

    .contact-kv-list {{
        display: flex;
        flex-direction: column;
        gap: 0.55rem;
        font-size: 0.89rem;
        color: {DARK_CHARCOAL};
        line-height: 1.48;
    }}

    .contact-kv-label {{
        color: {DARK_CHARCOAL};
        font-weight: 700;
    }}

    .contact-link {{
        color: #1B7A4B !important;
        text-decoration: none !important;
        font-weight: 600;
        word-break: break-word;
    }}

    .contact-link:hover {{
        color: {PRIMARY_GREEN} !important;
        text-decoration: underline !important;
    }}

    .contact-bottom-wave {{
        margin-top: 1.25rem;
        height: 52px;
        width: 100%;
        background-image: {_HERO_WAVE_SVG};
        background-repeat: no-repeat;
        background-position: bottom center;
        background-size: 100% 52px;
        border-radius: 8px;
    }}

    /* Secondary navigation buttons */
    .st-key-back_home_btn button {{
        background-color: {SOFT_CREAM} !important;
        color: {PRIMARY_GREEN} !important;
        border: 1px solid {PRIMARY_GREEN} !important;
        border-radius: 7px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.15rem !important;
    }}

    .st-key-back_home_btn button:hover {{
        background-color: rgba(46, 139, 87, 0.08) !important;
    }}

    /* ======================================================================
       Responsive Adjustments
       ====================================================================== */
    @media (max-width: 900px) {{
        [data-testid="stMainBlockContainer"] {{
            padding-left: 1.25rem !important;
            padding-right: 1.25rem !important;
        }}

        .st-key-hero_section {{
            padding: 1rem 0.75rem 1.6rem 0.75rem !important;
        }}
    }}

    @media (max-width: 768px) {{
        [data-testid="stSidebar"][aria-expanded="false"] {{
            width: 64px !important;
            min-width: 64px !important;
            max-width: 64px !important;
        }}

        [data-testid="stExpandSidebarButton"] {{
            left: 46px !important;
        }}
    }}
    </style>
    """
    st.html(css)
