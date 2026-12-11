import streamlit as st



def get_palette(theme=None):
    """Return the application's centralized theme colors."""
    if theme is None:
        theme = st.session_state.get("theme", "dark")

    if theme == "light":
        return {
            "background": "#F5F1E6",
            "card": "#E6ECDD",
            "text": "#263D32",
            "muted": "#68776B",
            "accent": "#648767",
            "border": "#C8D4C4",
            "input": "#EEF2E8",
            "secondary": "#648767",
            "chart": "#E6ECDD",
            "pill_background": "#DCE5D5",
            "pill_text": "#263D32",
            "pill_border": "#B7C8B4",
        }

    return {
        "background": "#172B24",
        "card": "#263D32",
        "text": "#F5F1E6",
        "muted": "#C5D0C5",
        "accent": "#F2C94C",
        "border": "#52665A",
        "input": "#263D32",
        "secondary": "#648767",
        "chart": "#263D32",
        "pill_background": "#314B3D",
        "pill_text": "#F5F1E6",
        "pill_border": "#648767",
    }



def apply_global_styles():
    """Apply all shared application CSS in one place."""
    colors = get_palette()
    css_values = {
        "BG": colors["background"],
        "CARD": colors["card"],
        "TEXT": colors["text"],
        "MUTED": colors["muted"],
        "ACCENT": colors["accent"],
        "BORDER": colors["border"],
        "INPUT": colors["input"],
        "SECONDARY": colors["secondary"],
        "CHART_BG": colors["chart"],
        "PILL_BG": colors["pill_background"],
        "PILL_TEXT": colors["pill_text"],
        "PILL_BORDER": colors["pill_border"],
    }
    BG = css_values["BG"]
    CARD = css_values["CARD"]
    TEXT = css_values["TEXT"]
    MUTED = css_values["MUTED"]
    ACCENT = css_values["ACCENT"]
    BORDER = css_values["BORDER"]
    INPUT = css_values["INPUT"]
    SECONDARY = css_values["SECONDARY"]
    CHART_BG = css_values["CHART_BG"]
    PILL_BG = css_values["PILL_BG"]
    PILL_TEXT = css_values["PILL_TEXT"]
    PILL_BORDER = css_values["PILL_BORDER"]

    st.markdown(f"""
    <style>

    /* ==========================================
       MAIN APPLICATION
    ========================================== */

    .stApp,
    [data-testid="stAppViewContainer"] {{
        background-color: {BG};
        color: {TEXT};
    }}

    /* Hide Streamlit's automatic sidebar and page navigation completely. */
    [data-testid="stSidebar"],
    [data-testid="stSidebarNav"],
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="collapsedControl"] {{
        display: none !important;
        width: 0 !important;
        min-width: 0 !important;
    }}

    [data-testid="stAppViewContainer"] > .main {{
        margin-left: 0 !important;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    [data-testid="stDecoration"] {{
        display: none;
    }}


    /* ==========================================
       COMPACT DASHBOARD SPACING
    ========================================== */

    .block-container {{
        max-width: 100% !important;
        width: 100% !important;
        padding: 0.7rem 1.1rem 1.2rem 1.1rem !important;
    }}

    [data-testid="stVerticalBlock"] {{
        gap: 0.55rem;
    }}

    [data-testid="stHorizontalBlock"] {{
        gap: 0.8rem !important;
    }}

    h1 {{
        margin-top: 0.2rem !important;
        margin-bottom: 0.35rem !important;
        color: {TEXT} !important;
    }}

    h2, h3, h4, h5, h6 {{
        margin-top: 0.3rem !important;
        margin-bottom: 0.4rem !important;
        color: {TEXT} !important;
    }}

    p, li, label {{
        color: {TEXT};
    }}

    hr {{
        border-color: {BORDER} !important;
        margin-top: 0.55rem !important;
        margin-bottom: 0.75rem !important;
    }}


    /* ==========================================
       BRAND
    ========================================== */

    .brand {{
        font-size: 1.25rem;
        font-weight: 800;
        color: {ACCENT};
        white-space: nowrap;
        padding-top: 7px;
    }}


    /* ==========================================
       NAVIGATION BUTTONS
    ========================================== */

    .nav-button .stButton > button {{
        width: 100%;
        min-height: 38px;
        background-color: transparent !important;
        color: {TEXT} !important;
        border: 1px solid transparent !important;
        border-radius: 9px !important;
        font-weight: 600;
        white-space: nowrap;
    }}

    .nav-button .stButton > button:hover {{
        background-color: {CARD} !important;
        border-color: {BORDER} !important;
        color: {ACCENT} !important;
    }}

    .nav-button .stButton > button:focus {{
        outline: none !important;
        box-shadow: none !important;
    }}

    /* Theme toggle */

    .theme-button .stButton > button {{
        width: 40px;
        min-width: 40px;
        min-height: 38px;
        padding: 0;
        background-color: {CARD} !important;
        color: {TEXT} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 9px !important;
        font-size: 17px;
    }}


    /* ==========================================
       CARDS AND CONTAINERS
    ========================================== */

    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 12px !important;
    }}

    [data-testid="stVerticalBlockBorderWrapper"] > div {{
        background-color: transparent;
    }}


    /* ==========================================
       GENERAL BUTTONS
    ========================================== */

    .stButton > button {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 9px !important;
        min-height: 38px;
        font-weight: 600;
        transition: all 0.2s ease;
    }}

    .stButton > button:hover {{
        border-color: {ACCENT} !important;
        color: {ACCENT} !important;
    }}

    .stButton > button[kind="primary"] {{
        background-color: {SECONDARY} !important;
        color: #FFFFFF !important;
        border: none !important;
    }}

    .stButton > button[kind="primary"]:hover {{
        background-color: {ACCENT} !important;
        color: #263D32 !important;
    }}


    /* ==========================================
       DOWNLOAD BUTTON
    ========================================== */

    [data-testid="stDownloadButton"] button {{
        background-color: {SECONDARY} !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 9px !important;
        font-weight: 600;
    }}

    [data-testid="stDownloadButton"] button:hover {{
        background-color: {ACCENT} !important;
        color: #263D32 !important;
    }}


    /* ==========================================
       INPUT FIELDS
    ========================================== */

    [data-baseweb="input"] {{
        background-color: {INPUT} !important;
        border-color: {BORDER} !important;
        border-radius: 8px !important;
    }}

    [data-baseweb="select"] {{
        background-color: {INPUT} !important;
    }}

    input {{
        color: {TEXT} !important;
    }}

    [data-testid="stDateInput"] label {{
        color: {TEXT} !important;
    }}


    /* ==========================================
       METRIC CARDS
    ========================================== */

    [data-testid="stMetric"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 12px !important;
        padding: 13px !important;
    }}

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"] {{
        color: {TEXT} !important;
    }}

    [data-testid="stMetricDelta"] {{
        color: {ACCENT} !important;
    }}


    /* ==========================================
       BADGES AND PILLS (THEME-AWARE)
    ========================================== */

    /* Streamlit badges */
    [data-testid="stBadge"],
    [data-testid="stBadge"] span,
    [data-testid="stBadge"] p,
    [data-testid="stBadge"] div {{
        background-color: {PILL_BG} !important;
        color: {PILL_TEXT} !important;
        border-color: {PILL_BORDER} !important;
    }}

    /* Streamlit pills and selectable chips */
    [data-testid="stPills"] button,
    [data-testid="stPills"] button span,
    [data-testid="stPills"] label,
    [data-testid="stPills"] [role="radio"],
    [data-testid="stPills"] [role="radio"] span,
    [data-baseweb="tag"],
    [data-baseweb="tag"] span,
    [data-baseweb="tag"] div {{
        background-color: {PILL_BG} !important;
        color: {PILL_TEXT} !important;
        border-color: {PILL_BORDER} !important;
        opacity: 1 !important;
    }}

    [data-testid="stPills"] button,
    [data-testid="stPills"] [role="radio"],
    [data-baseweb="tag"] {{
        border: 1px solid {PILL_BORDER} !important;
        border-radius: 999px !important;
    }}

    /* Keep text and icons readable inside every badge/chip state. */
    [data-testid="stBadge"] *,
    [data-testid="stPills"] *,
    [data-baseweb="tag"] * {{
        color: {PILL_TEXT} !important;
        opacity: 1 !important;
    }}

    [data-testid="stPills"] button:hover {{
        border-color: {ACCENT} !important;
        color: {TEXT} !important;
    }}

    [data-testid="stPills"] button[aria-pressed="true"] {{
        background-color: {SECONDARY} !important;
        color: #FFFFFF !important;
        border-color: {SECONDARY} !important;
    }}

    [data-testid="stPills"] button[aria-pressed="true"] * {{
        color: #FFFFFF !important;
    }}

    /* Custom HTML badges and pills used by individual pages */
    .badge, .pill, .status-badge, .status-pill {{
        background-color: {PILL_BG} !important;
        color: {PILL_TEXT} !important;
        border: 1px solid {PILL_BORDER} !important;
    }}

    .badge *, .pill *, .status-badge *, .status-pill * {{
        color: {PILL_TEXT} !important;
    }}


    /* ==========================================
       ALERTS
    ========================================== */

    [data-testid="stAlert"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 10px !important;
    }}

    [data-testid="stAlert"] p {{
        color: {TEXT} !important;
    }}


    /* ==========================================
       DATA TABLES
    ========================================== */

    [data-testid="stDataFrame"] {{
        border: 1px solid {BORDER};
        border-radius: 10px;
        overflow: hidden;
    }}


    /* ==========================================
       CAPTIONS
    ========================================== */

    [data-testid="stCaptionContainer"] p {{
        color: {MUTED} !important;
    }}


    /* ==========================================
       RESPONSIVE LAYOUT
    ========================================== */

    @media (max-width: 768px) {{

        .block-container {{
            padding: 0.6rem 0.7rem 1rem 0.7rem !important;
        }}

        [data-testid="stHorizontalBlock"] {{
            gap: 0.5rem !important;
        }}

        .brand {{
            font-size: 0.95rem;
        }}

    }}


    /* ==========================================
       LINK BUTTONS
    ========================================== */

    [data-testid="stLinkButton"] a {{
        background-color: {PILL_BG} !important;
        color: {PILL_TEXT} !important;
        border: 1px solid {PILL_BORDER} !important;
        border-radius: 999px !important;
        font-weight: 600 !important;
        text-decoration: none !important;
    }}

    [data-testid="stLinkButton"] a:hover {{
        border-color: {ACCENT} !important;
        color: {ACCENT} !important;
    }}

    [data-testid="stLinkButton"] a * {{
        color: inherit !important;
    }}

    /* ==========================================
       HOME PAGE
    ========================================== */

    .home-hero {{
        min-height: 68vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 35px 20px;
        color: {TEXT};
    }}

    .home-icon {{
        font-size: 3.5rem;
        margin-bottom: 12px;
    }}

    .home-title {{
        font-size: clamp(2rem, 5vw, 3.5rem);
        font-weight: 800;
        margin: 0 0 12px 0;
        color: {TEXT};
    }}

    .home-description {{
        font-size: 1.1rem;
        max-width: 720px;
        line-height: 1.8;
        opacity: 0.85;
        color: {TEXT};
    }}

    .home-divider {{
        width: 90px;
        height: 3px;
        background: {SECONDARY};
        border-radius: 5px;
        margin: 28px 0;
    }}

    .home-tagline {{
        font-size: 1rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        opacity: 0.8;
        color: {TEXT};
    }}

    .home-disclaimer {{
        font-size: 0.78rem;
        max-width: 650px;
        margin-top: 45px;
        opacity: 0.65;
        color: {MUTED};
    }}

    </style>
    """, unsafe_allow_html=True)



def style_chart(fig, colors=None, height=340):
    """Apply the shared theme to a Plotly figure."""
    if colors is None:
        colors = get_palette()

    fig.update_layout(
        template="none",
        paper_bgcolor=colors["card"],
        plot_bgcolor=colors["card"],
        font=dict(family="Arial", size=12, color=colors["text"]),
        margin=dict(l=20, r=20, t=25, b=20),
        height=height,
        hoverlabel=dict(
            bgcolor=colors["card"],
            font_color=colors["text"],
            bordercolor=colors["border"],
        ),
        xaxis=dict(
            title_font=dict(color=colors["text"]),
            tickfont=dict(color=colors["text"]),
            showgrid=False,
            showline=True,
            linecolor=colors["border"],
        ),
        yaxis=dict(
            title_font=dict(color=colors["text"]),
            tickfont=dict(color=colors["text"]),
            showgrid=True,
            gridcolor=colors["border"],
            zeroline=False,
            rangemode="tozero",
        ),
    )
    return fig
