import streamlit as st

st.markdown("""
<div class="home-hero">
    <div class="home-icon">⚡</div>
    <h1 class="home-title">Watt's the Forecast?</h1>
    <p class="home-description">
        Generate an estimated appliance energy consumption
        profile for an entire day, hour by hour.
    </p>
</div>
""", unsafe_allow_html=True)

_, cta_col, _ = st.columns([1, 1, 1])

with cta_col:
    if st.button(
        "Start a forecast",
        type="primary",
        key="home_cta",
        width="stretch",
    ):
        st.switch_page("pages/calculate.py")

st.markdown("""
<div class="home-footer">
    <p class="home-tagline">Predicting energy, one hour at a time. ⚡</p>
    <p class="home-disclaimer">
        Disclaimer: Generated values are estimates based on
        historical patterns and should not be considered
        actual measurements or guaranteed future consumption.
    </p>
</div>
""", unsafe_allow_html=True)