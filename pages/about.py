import streamlit as st

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("About the project")

st.caption(
    "The application, the dataset behind it, how estimates are "
    "made, and how well the model performs."
)


# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

with st.container(border=True, key="card_overview"):

    st.subheader("💡 Project overview")

    st.write(
        """
        **Watt's the Forecast?** is a machine learning-based
        application designed to generate estimated household
        appliance energy consumption profiles for an entire day.
        It uses historical consumption patterns, environmental
        variables, and temporal factors to produce hourly
        energy consumption estimates.
        """
    )


# --------------------------------------------------
# HOW IT WORKS + MODEL (side by side, equal height)
# --------------------------------------------------

method_col, model_col = st.columns(2, gap="medium")

with method_col:

    with st.container(border=True, key="card_method", height="stretch"):

        st.subheader("⚙️ How estimates are made")

        st.write(
            """
            The project follows a machine learning workflow of
            data preparation, exploratory data analysis, feature
            selection, model training, and evaluation. A
            chronological 80/20 training and testing split was
            used to preserve the time order of the observations.
            """
        )

        st.markdown("#### From date to forecast")

        st.markdown(
            """
            1. **Date selection:** the user selects a date for the forecast.
            2. **Weekday identification:** the application identifies the selected date's weekday.
            3. **Historical profile:** the matching hourly historical profile is retrieved.
            4. **Model prediction:** the trained Linear Regression model estimates each hour.
            5. **Results:** the 24-hour profile is shown through charts, metrics, and a downloadable file.
            """
        )

with model_col:

    with st.container(border=True, key="card_model", height="stretch"):

        st.subheader("🤖 Model: Linear Regression")

        st.write(
            """
            Linear Regression was selected as the final model after
            evaluating and comparing several tested approaches. A
            nonnegative adjustment prevents negative estimated
            consumption values.
            """
        )

        st.markdown("#### Configuration")

        st.markdown(
            """
            - **Selected predictors:** 26
            - **Training/testing split:** 80/20
            - **Split method:** chronological, to preserve time order
            - **Prediction adjustment:** clip negative values to zero
            """
        )


# --------------------------------------------------
# MODEL PERFORMANCE (full width)
# --------------------------------------------------

with st.container(border=True, key="card_performance"):

    st.subheader("📈 Performance on the test set")

    score_col, explain_col = st.columns([1, 1.2], gap="large")

    with score_col:

        m1, m2, m3 = st.columns(3)

        m1.metric("MAE (Wh)", "51.09", help="Mean Absolute Error", height="stretch")
        m2.metric("RMSE (Wh)", "85.91", help="Root Mean Squared Error", height="stretch")
        m3.metric("R²", "0.1094", help="Coefficient of Determination", height="stretch")

    with explain_col:

        st.markdown(
            """
            - **MAE:** on average, estimates were about 51.09 Wh
              away from actual consumption.
            - **RMSE:** weighting larger errors more heavily gives
              an error of about 85.91 Wh.
            - **R²:** the model explained about 10.94% of the
              variation in appliance energy consumption.
            """
        )

    st.info(
        "The model has modest predictive performance. "
        "Its estimates should be interpreted with this limitation in mind."
    )


# --------------------------------------------------
# DATASET + LIMITATIONS (side by side)
# --------------------------------------------------

data_col, limits_col = st.columns(2, gap="medium")

with data_col:

    with st.container(border=True, key="card_dataset", height="stretch"):

        st.subheader("📊 Dataset")

        st.write(
            """
            The project uses the **Appliances Energy Prediction Dataset**
            from the UCI Machine Learning Repository.
            """
        )

        d1, d2, d3 = st.columns(3)

        d1.metric("Observations", "19,735")
        d2.metric("Original features", "29")
        d3.metric("Sampling interval", "10 min")

        st.markdown(
            """
            - **Collection period:** January 11 to May 27, 2016
            - **Location:** a residential house in Belgium
            - **Target variable:** `Appliances` (Wh)
            - **Environmental variables:** indoor and outdoor
              temperature and humidity, atmospheric pressure,
              wind speed, and visibility
            - **Temporal variables:** hour of the day and day of the week
            """
        )

        st.link_button(
            "View the dataset on UCI",
            "https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction"
        )

with limits_col:

    with st.container(border=True, key="card_limits", height="stretch"):

        st.subheader("⚠️ Limitations")

        st.write(
            """
            The generated values are estimates and should not be treated
            as exact measurements or guaranteed future consumption.
            """
        )

        st.markdown(
            """
            - **Limited dataset coverage:** the dataset represents
              only one residential house.
            - **Limited collection period:** the observations cover
              a relatively short period.
            - **Predictive performance:** the model explains only
              a modest proportion of the variation in the test set.
            - **Historical inputs:** predictions use historical hourly
              and weekday profiles instead of actual future weather
              or sensor measurements.
            - **Aggregate consumption:** the target represents total
              appliance energy consumption, not individual appliance use.
            """
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    "<p class='page-note'>Watt's the Forecast? · "
    "Predicting energy, one hour at a time. ⚡</p>",
    unsafe_allow_html=True
)