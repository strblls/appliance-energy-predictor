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

nav = st.columns([2.8, 1, 1, 1, 0.45])

a = nav[0]
with a:
    st.markdown("<div class='brand'>⚡ Watt's the Forecast?</div>", unsafe_allow_html=True)

with nav[1]:
    st.markdown('<div class="nav-button">', unsafe_allow_html=True)
    if st.button("🏠  Home", key="nav_home", use_container_width=True):
        st.switch_page(home_page)
    st.markdown("</div>", unsafe_allow_html=True)

with nav[2]:
    st.markdown('<div class="nav-button">', unsafe_allow_html=True)
    if st.button("⚡  Calculate", key="nav_calculate", use_container_width=True):
        st.switch_page(calculate_page)
    st.markdown("</div>", unsafe_allow_html=True)

with nav[3]:
    st.markdown('<div class="nav-button">', unsafe_allow_html=True)
    if st.button("ℹ️  About", key="nav_about", use_container_width=True):
        st.switch_page(about_page)
    st.markdown("</div>", unsafe_allow_html=True)

with nav[4]:
    st.markdown('<div class="theme-button">', unsafe_allow_html=True)
    if st.button(
        "☀️" if st.session_state.theme == "dark" else "🌙",
        key="theme_toggle",
        help="Switch between dark and light mode",
    ):
        st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

st.divider()
page.run()
