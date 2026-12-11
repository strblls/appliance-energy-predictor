import streamlit as st

st.markdown("""
<div class="home-hero">
    <div class="home-icon">⚡</div>
    <h1 class="home-title">Watt's the Forecast?</h1>
    <p class="home-description">
        Generate an estimated appliance energy consumption
        profile for an entire day with Watt's the Forecast!
    </p>
    <div class="home-divider"></div>
    <p class="home-tagline">Predicting energy, one hour at a time. ⚡</p>
    <p class="home-disclaimer">
        Disclaimer: Generated values are estimates based on
        historical patterns and should not be considered
        actual measurements or guaranteed future consumption.
    </p>
</div>
""", unsafe_allow_html=True)
