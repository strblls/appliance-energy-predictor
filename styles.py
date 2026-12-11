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
            "muted": "#5C6B5F",
            "accent": "#648767",
            "on_accent": "#FFFFFF",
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
        "on_accent": "#172B24",
        "border": "#52665A",
        "input": "#1E342B",
        "secondary": "#648767",
        "chart": "#263D32",
        "pill_background": "#314B3D",
        "pill_text": "#F5F1E6",
        "pill_border": "#648767",
    }


def apply_global_styles():
    """Apply all shared application CSS in one place."""
    c = get_palette()

    BG = c["background"]
    CARD = c["card"]
    TEXT = c["text"]
    MUTED = c["muted"]
    ACCENT = c["accent"]
    ON_ACCENT = c["on_accent"]
    BORDER = c["border"]
    INPUT = c["input"]
    SECONDARY = c["secondary"]
    PILL_BG = c["pill_background"]
    PILL_TEXT = c["pill_text"]
    PILL_BORDER = c["pill_border"]

    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Barlow:wght@500;600;700;800&display=swap');

    /* ==========================================
       TOKENS
       Cards are any st.container(border=True, key="card_...").
       Streamlit adds the class .st-key-<key>, which is stable
       across versions (unlike internal wrapper test ids).
    ========================================== */

    :root {{
        --radius-card: 14px;
        --radius-control: 10px;
        --display: 'Barlow', 'Source Sans Pro', 'Source Sans 3', sans-serif;
    }}


    /* ==========================================
       MAIN APPLICATION
    ========================================== */

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {{
        background-color: {BG};
        color: {TEXT};
    }}

    /* Streamlit's own header sat on top of the nav bar and could
       cover the theme toggle; the app has its own navigation. */
    [data-testid="stHeader"],
    [data-testid="stDecoration"],
    [data-testid="stSidebar"],
    [data-testid="stSidebarNav"],
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="collapsedControl"] {{
        display: none !important;
    }}

    .block-container,
    [data-testid="stMainBlockContainer"] {{
        max-width: 1280px !important;
        padding: 0 1.5rem 2.5rem 1.5rem !important;
        margin: 0 auto;
    }}

    [data-testid="stVerticalBlock"] {{ gap: 0.75rem; }}
    [data-testid="stHorizontalBlock"] {{ gap: 1rem !important; }}


    /* ==========================================
       TYPOGRAPHY
    ========================================== */

    h1, h2, h3, h4 {{
        font-family: var(--display) !important;
        color: {TEXT} !important;
        letter-spacing: -0.01em;
    }}

    h1 {{
        font-size: 2.1rem !important;
        font-weight: 800 !important;
        margin: 0.25rem 0 0.1rem 0 !important;
        padding: 0 !important;
    }}

    h2, h3 {{
        font-size: 1.2rem !important;
        font-weight: 700 !important;
        margin: 0 0 0.35rem 0 !important;
        padding: 0 !important;
    }}

    h4 {{
        font-size: 1rem !important;
        font-weight: 700 !important;
        margin: 0.25rem 0 0.25rem 0 !important;
        padding: 0 !important;
    }}

    /* Hide the anchor-link icons Streamlit adds beside headings. */
    [data-testid="stHeaderActionElements"] {{ display: none !important; }}

    p, li, label {{ color: {TEXT}; }}

    p, li {{ line-height: 1.6; }}

    [data-testid="stCaptionContainer"] p {{
        color: {MUTED} !important;
    }}

    hr {{
        border-color: {BORDER} !important;
        margin: 0.75rem 0 1rem 0 !important;
    }}

    code {{
        background-color: {PILL_BG} !important;
        color: {TEXT} !important;
    }}


    /* ==========================================
       TOP NAVIGATION
    ========================================== */

    .st-key-topnav {{
        border-bottom: 1px solid {BORDER};
        padding: 0.6rem 0;
        margin-bottom: 1.25rem;
    }}

    .brand {{
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-family: var(--display);
        font-size: 1.3rem;
        font-weight: 800;
        color: {TEXT};
        white-space: nowrap;
    }}

    .brand-bolt {{ color: {ACCENT}; }}

    [class*="st-key-nav_"] .stButton button {{
        background-color: transparent !important;
        color: {TEXT} !important;
        border: 1px solid transparent !important;
        border-radius: var(--radius-control) !important;
        min-height: 38px;
        font-weight: 600;
        white-space: nowrap;
    }}

    [class*="st-key-nav_"] .stButton button:hover {{
        background-color: {CARD} !important;
        color: {ACCENT} !important;
    }}

    .st-key-theme_toggle {{
        display: flex;
        justify-content: flex-end;
    }}

    .st-key-theme_toggle .stButton button {{
        width: 40px;
        min-width: 40px;
        min-height: 38px;
        padding: 0 !important;
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: var(--radius-control) !important;
        font-size: 17px;
    }}


    /* ==========================================
       CARDS
    ========================================== */

    [class*="st-key-card"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: var(--radius-card) !important;
        padding: 1.1rem 1.2rem !important;
    }}

    /* Cards and metrics sharing a row stretch to the same height
       (paired with height="stretch" in the page code). */
    [data-testid="stHorizontalBlock"] {{
        align-items: stretch;
    }}

    /* Hero card on the Calculate page gets more presence. */
    .st-key-card_main_chart {{
        border-top: 3px solid {ACCENT} !important;
    }}


    /* ==========================================
       BUTTONS
    ========================================== */

    .stButton button {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
        border: 1px solid {BORDER} !important;
        border-radius: var(--radius-control) !important;
        min-height: 40px;
        font-weight: 600;
        transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
    }}

    .stButton button:hover {{
        border-color: {ACCENT} !important;
        color: {ACCENT} !important;
    }}

    .stButton [data-testid="stBaseButton-primary"],
    [data-testid="stDownloadButton"] button {{
        background-color: {SECONDARY} !important;
        color: #FFFFFF !important;
        border: 1px solid {SECONDARY} !important;
        border-radius: var(--radius-control) !important;
        font-weight: 700 !important;
    }}

    .stButton [data-testid="stBaseButton-primary"]:hover,
    [data-testid="stDownloadButton"] button:not(:disabled):hover {{
        background-color: {ACCENT} !important;
        border-color: {ACCENT} !important;
        color: {ON_ACCENT} !important;
    }}

    [data-testid="stBaseButton-primary"] *,
    [data-testid="stDownloadButton"] button * {{
        color: inherit !important;
    }}

    [data-testid="stDownloadButton"] button:disabled {{
        background-color: transparent !important;
        border: 1px dashed {BORDER} !important;
        color: {MUTED} !important;
        cursor: not-allowed;
    }}

    /* Visible keyboard focus everywhere. */
    button:focus-visible,
    a:focus-visible,
    input:focus-visible {{
        outline: 2px solid {ACCENT} !important;
        outline-offset: 2px !important;
        box-shadow: none !important;
    }}


    /* ==========================================
       INPUTS AND DATE PICKER
    ========================================== */

    [data-baseweb="input"],
    [data-baseweb="base-input"],
    [data-baseweb="select"] > div {{
        background-color: {INPUT} !important;
        border-color: {BORDER} !important;
        border-radius: 8px !important;
    }}

    input {{ color: {TEXT} !important; }}

    [data-testid="stWidgetLabel"] p {{
        color: {TEXT} !important;
        font-weight: 600;
    }}

    [data-baseweb="popover"] [data-baseweb="calendar"],
    [data-baseweb="popover"] [data-baseweb="calendar"] > div,
    [data-baseweb="popover"] [data-baseweb="calendar"] div[role="grid"] {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
    }}

    [data-baseweb="calendar"] [role="gridcell"] div {{
        color: {TEXT} !important;
    }}

    [data-baseweb="calendar"] [aria-selected="true"] div {{
        background-color: {ACCENT} !important;
        color: {ON_ACCENT} !important;
    }}


    /* ==========================================
       METRICS (read like a meter display)
    ========================================== */

    [data-testid="stMetric"] {{
        background-color: {CARD};
        border: 1px solid {BORDER};
        border-radius: var(--radius-card);
        padding: 0.9rem 1rem;
    }}

    /* Inside a card, metrics become flat tiles instead of a card-in-a-card. */
    [class*="st-key-card"] [data-testid="stMetric"] {{
        background-color: {PILL_BG};
        border: none;
        padding: 0.75rem 0.85rem;
    }}

    [class*="st-key-card"] [data-testid="stMetricValue"] {{
        font-size: 1.6rem !important;
    }}

    [data-testid="stMetricLabel"] p {{
        color: {MUTED} !important;
        font-size: 0.85rem !important;
        font-weight: 600 !important;
    }}

    [data-testid="stMetricValue"] {{
        font-family: var(--display);
        font-weight: 700;
        font-variant-numeric: tabular-nums;
        color: {TEXT} !important;
    }}

    [data-testid="stMetricDelta"],
    [data-testid="stMetricDelta"] * {{
        color: {MUTED} !important;
    }}

    [data-testid="stMetricDelta"] svg {{ display: none; }}


    /* ==========================================
       BADGES AND PILLS (THEME-AWARE)
    ========================================== */

    [data-testid="stBadge"],
    [data-testid="stBadge"] *,
    [data-baseweb="tag"],
    [data-baseweb="tag"] * {{
        background-color: {PILL_BG} !important;
        color: {PILL_TEXT} !important;
        border-color: {PILL_BORDER} !important;
        opacity: 1 !important;
    }}

    .badge, .pill, .status-badge, .status-pill {{
        background-color: {PILL_BG} !important;
        color: {PILL_TEXT} !important;
        border: 1px solid {PILL_BORDER} !important;
    }}


    /* ==========================================
       ALERTS
    ========================================== */

    [data-testid="stAlert"] > div {{
        background-color: {PILL_BG} !important;
        border: 1px solid {PILL_BORDER} !important;
        border-radius: var(--radius-control) !important;
    }}

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] svg {{
        color: {TEXT} !important;
        fill: {TEXT} !important;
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

    [data-testid="stLinkButton"] a * {{ color: inherit !important; }}


    /* ==========================================
       CALCULATE PAGE
    ========================================== */

    .insight-list {{
        margin: 0;
        padding-left: 1.1rem;
    }}

    .insight-list li {{
        margin-bottom: 0.45rem;
    }}

    .insight-list li::marker {{
        color: {ACCENT};
    }}

    .page-note {{
        color: {MUTED};
        font-size: 0.85rem;
        border-top: 1px solid {BORDER};
        padding-top: 0.75rem;
        margin-top: 0.5rem;
    }}


    /* ==========================================
       HOME PAGE
    ========================================== */

    .home-hero {{
        min-height: 52vh;
        display: flex;
        flex-direction: column;
        justify-content: flex-end;
        align-items: center;
        text-align: center;
        padding: 2rem 1rem 1.5rem 1rem;
    }}

    .home-icon {{
        font-size: 3.25rem;
        line-height: 1;
        margin-bottom: 1rem;
    }}

    .home-title {{
        font-family: var(--display);
        font-size: clamp(2.4rem, 6vw, 4.25rem) !important;
        font-weight: 800 !important;
        line-height: 1.05;
        margin: 0 0 1rem 0 !important;
        color: {TEXT} !important;
    }}

    .home-description {{
        font-size: 1.15rem;
        max-width: 34rem;
        line-height: 1.7;
        color: {MUTED};
        margin: 0;
    }}

    .home-footer {{
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
        padding: 1.25rem 1rem 0 1rem;
    }}

    .home-tagline {{
        font-weight: 600;
        color: {TEXT};
        margin: 0;
    }}

    .home-disclaimer {{
        font-size: 0.8rem;
        max-width: 36rem;
        margin-top: 2.5rem;
        color: {MUTED};
    }}

    .st-key-home_cta .stButton button {{
        min-height: 48px;
        font-size: 1.05rem;
    }}


    /* ==========================================
       RESPONSIVE LAYOUT
    ========================================== */

    @media (max-width: 768px) {{

        .block-container,
        [data-testid="stMainBlockContainer"] {{
            padding: 0 0.8rem 1.5rem 0.8rem !important;
        }}

        /* Keep the nav on one row instead of stacking five rows. */
        .st-key-topnav [data-testid="stHorizontalBlock"] {{
            flex-wrap: nowrap !important;
            gap: 0.25rem !important;
        }}

        .st-key-topnav [data-testid="stColumn"] {{
            min-width: 0 !important;
            width: auto !important;
            flex: 1 1 auto !important;
        }}

        .brand-name {{ display: none; }}

        [class*="st-key-nav_"] button {{
            padding: 0 0.4rem !important;
            font-size: 0.9rem;
        }}

        h1 {{ font-size: 1.6rem !important; }}

        [class*="st-key-card"] {{
            padding: 0.9rem !important;
        }}
    }}

    @media (prefers-reduced-motion: reduce) {{
        * {{ transition: none !important; }}
    }}

    </style>
    """, unsafe_allow_html=True)


def style_chart(fig, colors=None, height=340):
    """Apply the shared theme to a Plotly figure."""
    if colors is None:
        colors = get_palette()

    fig.update_layout(
        template="none",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Source Sans Pro, Source Sans 3, sans-serif",
            size=13,
            color=colors["text"],
        ),
        margin=dict(l=10, r=10, t=10, b=10),
        height=height,
        showlegend=False,
        hoverlabel=dict(
            bgcolor=colors["card"],
            font_color=colors["text"],
            bordercolor=colors["border"],
        ),
        xaxis=dict(
            title_font=dict(color=colors["muted"]),
            tickfont=dict(color=colors["muted"]),
            showgrid=False,
            showline=True,
            linecolor=colors["border"],
        ),
        yaxis=dict(
            title_font=dict(color=colors["muted"]),
            tickfont=dict(color=colors["muted"]),
            showgrid=True,
            gridcolor=colors["border"],
            griddash="dot",
            zeroline=False,
            rangemode="tozero",
        ),
    )
    return fig