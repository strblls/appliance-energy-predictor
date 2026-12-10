
import streamlit as st

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("About the Project")

st.caption(
    "Learn about the application, dataset, prediction process, "
    "and machine learning model."
)

st.divider()


# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

with st.container(border=True):

    st.subheader("💡 Project Overview")

    st.write(
        """
        **Watt's the Forecast?** is a machine learning-based
        application designed to generate estimated household
        appliance energy consumption profiles for an entire day.

        The application uses historical consumption patterns,
        environmental variables, and temporal factors to produce
        hourly energy consumption estimates.
        """
    )


# --------------------------------------------------
# DATASET
# --------------------------------------------------

with st.container(border=True):

    st.subheader("📊 Dataset Information")

    st.write(
        """
        The project uses the **Appliances Energy Prediction Dataset**
        from the UCI Machine Learning Repository.
        """
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Observations", "19,735")
    col2.metric("Original Features", "29")
    col3.metric("Sampling Interval", "10 minutes")

    st.markdown("**Dataset details**")

    st.markdown(
        """
        - **Collection period:** January 11 to May 27, 2016
        - **Location:** A residential house in Belgium
        - **Target variable:** `Appliances` (Wh)
        - **Environmental variables:** Indoor and outdoor
          temperature and humidity, atmospheric pressure,
          wind speed, and visibility.
        - **Temporal variables:** Hour of the day and day of the week.
        """
    )

    st.link_button(
        "Visit UCI Machine Learning Repository",
        "https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction"
    )


# --------------------------------------------------
# PREDICTION METHODOLOGY
# --------------------------------------------------

with st.container(border=True):

    st.subheader("⚙️ Prediction Methodology")

    st.write(
        """
        The project follows a machine learning workflow involving
        data preparation, exploratory data analysis, feature
        selection, model training, and evaluation.

        A chronological 80/20 training and testing split was used
        to preserve the time order of the observations.
        """
    )

    st.markdown("**How the application generates estimates**")

    steps_col1, steps_col2 = st.columns(2)

    with steps_col1:

        st.markdown(
            """
            **01 — Date Selection**

            The user selects a date for the forecast.

            **02 — Weekday Identification**

            The application identifies the selected date's weekday.

            **03 — Historical Profile**

            The corresponding hourly historical profile is retrieved.
            """
        )

    with steps_col2:

        st.markdown(
            """
            **04 — Model Prediction**

            The trained Linear Regression model generates
            an estimate for each hour.

            **05 — Results Presentation**

            The application displays the 24-hour profile
            through charts, metrics, and downloadable results.
            """
        )


# --------------------------------------------------
# MACHINE LEARNING MODEL
# --------------------------------------------------

with st.container(border=True):

    st.subheader("🤖 Machine Learning Model")

    st.markdown("### Linear Regression")

    st.write(
        """
        Linear Regression was selected as the final model after
        evaluating and comparing several tested approaches.

        The final prediction process applies a nonnegative
        adjustment to prevent negative estimated consumption values.
        """
    )

    st.markdown("**Model configuration**")

    config_col1, config_col2 = st.columns(2)

    config_col1.markdown(
        """
        - **Selected predictors:** 26
        - **Training/testing split:** 80/20
        """
    )

    config_col2.markdown(
        """
        - **Split method:** Chronological
        - **Prediction adjustment:** Clip negative values to zero
        """
    )


# --------------------------------------------------
# MODEL PERFORMANCE
# --------------------------------------------------

with st.container(border=True):

    st.subheader("📈 Model Performance")

    st.write(
        """
        The final model was evaluated using the chronological
        test set and three regression evaluation metrics.
        """
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "MAE",
            "51.09 Wh",
            help="Mean Absolute Error"
        )

    with col2:
        st.metric(
            "RMSE",
            "85.91 Wh",
            help="Root Mean Squared Error"
        )

    with col3:
        st.metric(
            "R²",
            "0.1094",
            help="Coefficient of Determination"
        )

    st.divider()

    st.markdown("**Interpretation**")

    st.markdown(
        """
        - **MAE:** The average absolute difference between actual
          and predicted consumption was approximately 51.09 Wh.
        - **RMSE:** Larger prediction errors receive greater weight,
          resulting in an error of approximately 85.91 Wh.
        - **R²:** The model explained approximately 10.94% of the
          variation in appliance energy consumption in the test set.
        """
    )

    st.info(
        "The model has modest predictive performance. "
        "Its estimates should be interpreted with this limitation in mind."
    )


# --------------------------------------------------
# PROJECT LIMITATIONS
# --------------------------------------------------

with st.container(border=True):

    st.subheader("⚠️ Project Limitations")

    st.write(
        """
        The generated values are estimates and should not be treated
        as exact measurements or guaranteed future consumption.
        """
    )

    st.markdown(
        """
        - **Limited dataset coverage:** The dataset represents
          only one residential house.
        - **Limited collection period:** The observations cover
          a relatively short period.
        - **Predictive performance:** The model explains only
          a modest proportion of the variation in the test set.
        - **Historical inputs:** Predictions use historical hourly
          and weekday profiles instead of actual future weather
          or sensor measurements.
        - **Aggregate consumption:** The target represents total
          appliance energy consumption, not individual appliance use.
        """
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Watt's the Forecast? | Predicting energy, one hour at a time. ⚡"
)
