import streamlit as st

from styles import apply_global_styles, get_palette


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Watt's the Forecast?",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ==================================================
# 2. THEME MANAGEMENT
# ==================================================

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

colors = get_palette()
st.session_state.palette = colors
apply_global_styles()


# ==================================================
# 3. REGISTER APPLICATION PAGES
# ==================================================

home_page = st.Page("pages/home.py", title="Home", default=True)
calculate_page = st.Page("pages/calculate.py", title="Calculate")
about_page = st.Page("pages/about.py", title="About")

page = st.navigation(
    [home_page, calculate_page, about_page],
    position="hidden",
)


# ==================================================
# 4. HORIZONTAL NAVIGATION BAR
# ==================================================
# Buttons are styled through the classes Streamlit adds for each key
# (.st-key-nav_home, etc.), so no wrapper <div> tags are needed.

NAV_ITEMS = [
    ("nav_home", "Home", home_page),
    ("nav_calculate", "Calculate", calculate_page),
    ("nav_about", "About", about_page),
]

# Highlight the page the user is currently on.
active_key = next(
    (key for key, label, target in NAV_ITEMS if target.title == page.title),
    None,
)
if active_key:
    st.markdown(
        f"""<style>
        .st-key-{active_key} .stButton button {{
            color: {colors["accent"]} !important;
            border-color: {colors["border"]} !important;
            background-color: {colors["card"]} !important;
        }}
        </style>""",
        unsafe_allow_html=True,
    )

with st.container(key="topnav"):

    nav = st.columns([3, 1, 1, 1, 0.5], vertical_alignment="center")

    with nav[0]:
        st.markdown(
            "<div class='brand'><span class='brand-bolt'>⚡</span>"
            "<span class='brand-name'>Watt's the Forecast?</span></div>",
            unsafe_allow_html=True,
        )

    for column, (key, label, target) in zip(nav[1:4], NAV_ITEMS):
        with column:
            if st.button(label, key=key, width="stretch"):
                st.switch_page(target)

    with nav[4]:
        if st.button(
            "☀️" if st.session_state.theme == "dark" else "🌙",
            key="theme_toggle",
            help="Switch between dark and light mode",
        ):
            st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
            st.rerun()

page.run()