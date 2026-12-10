
import streamlit as st


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Watt's the Forecast?",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# 2. THEME MANAGEMENT
# ==================================================

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

dark = st.session_state.theme == "dark"


# ==================================================
# 3. COLOR PALETTE
# ==================================================

if dark:

    BG = "#172B24"
    CARD = "#263D32"
    TEXT = "#F5F1E6"
    MUTED = "#C5D0C5"
    ACCENT = "#F2C94C"
    BORDER = "#52665A"
    INPUT = "#263D32"
    SECONDARY = "#648767"
    CHART_BG = "#263D32"
    PILL_BG = "#314B3D"
    PILL_TEXT = "#F5F1E6"
    PILL_BORDER = "#648767"

else:

    BG = "#F5F1E6"
    CARD = "#E6ECDD"
    TEXT = "#263D32"
    MUTED = "#68776B"
    ACCENT = "#648767"
    BORDER = "#C8D4C4"
    INPUT = "#EEF2E8"
    SECONDARY = "#648767"
    CHART_BG = "#E6ECDD"
    PILL_BG = "#DCE5D5"
    PILL_TEXT = "#263D32"
    PILL_BORDER = "#B7C8B4"


# ==================================================
# 4. SHARED THEME PALETTE
# ==================================================

st.session_state.palette = {
    "background": BG,
    "card": CARD,
    "text": TEXT,
    "muted": MUTED,
    "accent": ACCENT,
    "border": BORDER,
    "input": INPUT,
    "secondary": SECONDARY,
    "chart": CHART_BG,
    "pill_background": PILL_BG,
    "pill_text": PILL_TEXT,
    "pill_border": PILL_BORDER
}


# ==================================================
# 5. REGISTER APPLICATION PAGES
# ==================================================

home_page = st.Page(
    "pages/home.py",
    title="Home",
    default=True
)

calculate_page = st.Page(
    "pages/calculate.py",
    title="Calculate"
)

about_page = st.Page(
    "pages/about.py",
    title="About"
)

# Register pages with Streamlit
page = st.navigation(
    [
        home_page,
        calculate_page,
        about_page
    ],
    position="hidden"
)


# ==================================================
# 6. GLOBAL CSS
# ==================================================

st.markdown(
    f"""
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

    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# 7. HORIZONTAL NAVIGATION BAR
# ==================================================

nav = st.columns([2.8, 1, 1, 1, 0.45])

with nav[0]:

    st.markdown(
        '<div class="brand">⚡ Watt\'s the Forecast?</div>',
        unsafe_allow_html=True
    )


with nav[1]:

    st.markdown('<div class="nav-button">', unsafe_allow_html=True)

    if st.button(
        "🏠  Home",
        key="nav_home",
        use_container_width=True
    ):
        st.switch_page(home_page)

    st.markdown("</div>", unsafe_allow_html=True)


with nav[2]:

    st.markdown('<div class="nav-button">', unsafe_allow_html=True)

    if st.button(
        "⚡  Calculate",
        key="nav_calculate",
        use_container_width=True
    ):
        st.switch_page(calculate_page)

    st.markdown("</div>", unsafe_allow_html=True)


with nav[3]:

    st.markdown('<div class="nav-button">', unsafe_allow_html=True)

    if st.button(
        "ℹ️  About",
        key="nav_about",
        use_container_width=True
    ):
        st.switch_page(about_page)

    st.markdown("</div>", unsafe_allow_html=True)


with nav[4]:

    st.markdown('<div class="theme-button">', unsafe_allow_html=True)

    if st.button(
        "☀️" if dark else "🌙",
        key="theme_toggle",
        help="Switch between dark and light mode"
    ):

        st.session_state.theme = (
            "light" if dark else "dark"
        )

        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


# ==================================================
# 8. NAVIGATION DIVIDER
# ==================================================

st.divider()


# ==================================================
# 9. RUN SELECTED PAGE
# ==================================================

page.run()
