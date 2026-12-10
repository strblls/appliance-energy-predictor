
import streamlit as st

st.html("""
<div style="
    min-height: 68vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 35px 20px;
">

    <div style="
        font-size: 3.5rem;
        margin-bottom: 12px;
    ">⚡</div>

    <h1 style="
        font-size: clamp(2rem, 5vw, 3.5rem);
        font-weight: 800;
        margin-bottom: 12px;
    ">
        Watt's the Forecast?
    </h1>

    <p style="
        font-size: 1.1rem;
        max-width: 720px;
        line-height: 1.8;
        opacity: 0.85;
    ">
        Generate an estimated appliance energy consumption
        profile for an entire day with Watt's the Forecast!
    </p>

    <div style="
        width: 90px;
        height: 3px;
        background: #648767;
        border-radius: 5px;
        margin: 28px 0;
    "></div>

    <p style="
        font-size: 1rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        opacity: 0.8;
    ">
        Predicting energy, one hour at a time. ⚡
    </p>

    <p style="
        font-size: 0.78rem;
        max-width: 650px;
        margin-top: 45px;
        opacity: 0.65;
    ">
        Disclaimer: Generated values are estimates based on
        historical patterns and should not be considered
        actual measurements or guaranteed future consumption.
    </p>

</div>
""")
