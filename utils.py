import streamlit as st
import pandas as pd
import joblib

from styles import get_palette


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



def generate_insights(results, weekday_data, selected_date):

    col = "Estimated Consumption (Wh)"
    avg = results[col].mean()
    insights, tips = [], []

    blocks = {
        "Night (00–05)": range(0, 6),
        "Morning (06–11)": range(6, 12),
        "Afternoon (12–17)": range(12, 18),
        "Evening (18–23)": range(18, 24),
    }
    totals = {
        name: results.loc[results["Hour Number"].isin(hours), col].sum()
        for name, hours in blocks.items()
    }
    top = max(totals, key=totals.get)
    insights.append(
        f"{top} has the highest estimated use "
        f"({totals[top] / sum(totals.values()):.0%} of the day)."
    )

    peak = results.loc[results[col].idxmax()]
    insights.append(
        f"The peak at {peak['Hour']} is about "
        f"{peak[col] / avg:.1f}× the daily average."
    )

    day_name = selected_date.strftime("%A")
    week_avg = weekday_data["Average Consumption (Wh)"].mean()
    this_day = weekday_data.loc[
        weekday_data["Day"] == day_name, "Average Consumption (Wh)"
    ].iloc[0]
    diff = (this_day - week_avg) / week_avg
    insights.append(
        f"Typical {day_name}s are {abs(diff):.0%} "
        f"{'above' if diff > 0 else 'below'} the weekly average."
    )

    low_hours = results.nsmallest(3, col)["Hour"].tolist()
    tips.append(
        "Shift flexible tasks (laundry, dishwasher, charging) "
        f"toward {', '.join(low_hours)}."
    )

    night_avg = results.loc[results["Hour Number"] < 6, col].mean()
    if night_avg > 0.7 * avg:
        tips.append(
            "Overnight use stays close to the daily average. "
            "Check standby or always-on appliances."
        )

    tips.append(f"Avoid stacking heavy appliances around {peak['Hour']}.")

    return insights, tips