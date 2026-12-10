
import streamlit as st
import pandas as pd
import joblib


@st.cache_resource
def load_model():
    return joblib.load("appliance_energy_model.joblib")


def predict_day(selected_date, bundle):

    model = bundle["model"]
    predictors = bundle["predictors"]
    historical_profile = bundle["historical_profile"]
    adjustment = bundle["prediction_adjustment"]

    day_of_week = selected_date.weekday()

    inputs = []

    for hour in range(24):
        sample = historical_profile.loc[
            [(hour, day_of_week)]
        ]
        inputs.append(sample[predictors])

    input_data = pd.concat(inputs, ignore_index=True)

    predictions = model.predict(input_data)

    if adjustment == "clip_at_zero":
        predictions = predictions.clip(min=0)

    results = pd.DataFrame({
        "Hour": [f"{hour:02d}:00" for hour in range(24)],
        "Hour Number": list(range(24)),
        "Estimated Consumption (Wh)": predictions.round(2)
    })

    return results


def get_weekday_profile(bundle):

    model = bundle["model"]
    predictors = bundle["predictors"]
    historical_profile = bundle["historical_profile"]
    adjustment = bundle["prediction_adjustment"]

    rows = []

    for day in range(7):

        inputs = []

        for hour in range(24):
            sample = historical_profile.loc[
                [(hour, day)]
            ]
            inputs.append(sample[predictors])

        input_data = pd.concat(inputs, ignore_index=True)
        predictions = model.predict(input_data)

        if adjustment == "clip_at_zero":
            predictions = predictions.clip(min=0)

        rows.append({
            "Day": [
                "Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"
            ][day],
            "Average Consumption (Wh)": float(
                predictions.mean()
            )
        })

    return pd.DataFrame(rows)


def get_palette():
    return st.session_state.get(
        "palette",
        {
            "background": "#172B24",
            "card": "#263D32",
            "text": "#F5F1E6",
            "muted": "#C5D0C5",
            "accent": "#F2C94C",
            "border": "#52665A",
            "input": "#263D32",
            "secondary": "#648767"
        }
    )
