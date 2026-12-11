import streamlit as st
import pandas as pd
import plotly.express as px

from utils import (
    load_model,
    predict_day,
    get_weekday_profile,
    generate_insights,
    get_palette
)
from styles import style_chart


VALUE_COL = "Estimated Consumption (Wh)"


# ==================================================
# 1. INITIALIZATION
# ==================================================

colors = get_palette()

try:
    bundle = load_model()
except Exception as e:
    st.error(f"Unable to load the prediction model: {e}")
    st.stop()

# Computed once near the top so both the insights and the
# weekday chart can use it.
try:
    weekday_data = get_weekday_profile(bundle)
    weekday_error = None
except Exception as e:
    weekday_data = None
    weekday_error = e


# ==================================================
# 2. PAGE HEADER
# ==================================================

st.title("Daily Energy Calculator")

st.caption(
    "Pick a date to generate an estimated 24-hour "
    "appliance energy consumption profile."
)


# ==================================================
# 3. FORECAST CONTROLS (one toolbar row)
# ==================================================

with st.container(border=True, key="card_controls"):

    date_col, generate_col, download_col = st.columns(
        [2, 1.2, 1.2],
        vertical_alignment="bottom"
    )

    with date_col:
        selected_date = st.date_input(
            "Forecast date",
            value=pd.Timestamp.today().date(),
            key="calculate_date"
        )

    with generate_col:
        generate = st.button(
            "Generate forecast",
            type="primary",
            width="stretch"
        )

# Generate forecast only when the button is clicked
if generate:

    try:
        with st.spinner("Generating your daily forecast..."):

            results = predict_day(selected_date, bundle)

            st.session_state.daily_results = results
            st.session_state.result_date = selected_date

    except Exception as e:
        st.error(f"Unable to generate forecast: {e}")


# ==================================================
# 4. RETRIEVE SAVED FORECAST
# ==================================================

has_results = (
    "daily_results" in st.session_state
    and "result_date" in st.session_state
)

if has_results:

    results = st.session_state.daily_results
    result_date = st.session_state.result_date

    average = results[VALUE_COL].mean()

    peak_index = results[VALUE_COL].idxmax()
    lowest_index = results[VALUE_COL].idxmin()

    peak_value = results.loc[peak_index, VALUE_COL]
    lowest_value = results.loc[lowest_index, VALUE_COL]

    peak_hour = results.loc[peak_index, "Hour"]
    lowest_hour = results.loc[lowest_index, "Hour"]

# Download sits in the toolbar so it is always in the same place;
# it stays disabled until a forecast exists.
with download_col:
    st.download_button(
        "Download CSV",
        data=(
            results.to_csv(index=False).encode("utf-8")
            if has_results else b""
        ),
        file_name=(
            f"energy_forecast_{result_date}.csv"
            if has_results else "energy_forecast.csv"
        ),
        mime="text/csv",
        disabled=not has_results,
        width="stretch"
    )


# ==================================================
# 5. SUMMARY METRICS
# ==================================================

avg_col, peak_col, low_col = st.columns(3)

with avg_col:
    st.metric(
        "Daily average",
        f"{average:.2f} Wh" if has_results else "—",
        delta="Across 24 hours" if has_results else None,
        delta_color="off",
        height="stretch"
    )

with peak_col:
    st.metric(
        "Peak hour",
        peak_hour if has_results else "—",
        delta=f"{peak_value:.2f} Wh" if has_results else None,
        delta_color="off",
        height="stretch"
    )

with low_col:
    st.metric(
        "Lowest hour",
        lowest_hour if has_results else "—",
        delta=f"{lowest_value:.2f} Wh" if has_results else None,
        delta_color="off",
        height="stretch"
    )


# ==================================================
# 6. MAIN HOURLY GRAPH
# ==================================================

with st.container(border=True, key="card_main_chart"):

    st.subheader("Hourly energy consumption")

    if has_results:

        st.caption(
            f"Estimated profile for "
            f"{result_date.strftime('%A, %B %d, %Y')}"
        )

        fig = px.line(
            results,
            x="Hour",
            y=VALUE_COL,
            markers=True,
            labels={
                "Hour": "Time of day",
                VALUE_COL: "Consumption (Wh)"
            }
        )

        fig.update_traces(
            line=dict(color=colors["accent"], width=3),
            marker=dict(size=7, color=colors["secondary"]),
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Estimated consumption: %{y:.2f} Wh"
                "<extra></extra>"
            )
        )

        fig = style_chart(fig, colors, 420)

        fig.update_xaxes(tickmode="linear", dtick=2)

        st.plotly_chart(
            fig,
            width="stretch",
            config={"displayModeBar": False}
        )

    else:

        st.info(
            "Pick a date above and select Generate forecast "
            "to see the hourly profile."
        )


# ==================================================
# 7. INSIGHTS & SUGGESTIONS
# ==================================================

if has_results and weekday_data is not None:

    insights, tips = generate_insights(results, weekday_data, result_date)

    with st.container(border=True, key="card_insights"):

        st.subheader("💡 What this means")

        insight_col, tip_col = st.columns(2, gap="large")

        with insight_col:
            st.markdown("#### What the forecast shows")
            st.markdown(
                "<ul class='insight-list'>"
                + "".join(f"<li>{line}</li>" for line in insights)
                + "</ul>",
                unsafe_allow_html=True
            )

        with tip_col:
            st.markdown("#### Suggestions")
            st.markdown(
                "<ul class='insight-list'>"
                + "".join(f"<li>{line}</li>" for line in tips)
                + "</ul>",
                unsafe_allow_html=True
            )

        st.caption(
            "Based on the model's estimated pattern for a typical "
            f"{result_date.strftime('%A')}, not measured consumption."
        )


# ==================================================
# 8. CONSUMPTION ANALYSIS
# ==================================================

st.subheader("Consumption analysis")

chart_left, chart_right = st.columns(2, gap="medium")


# ==================================================
# 9. HOURLY CONSUMPTION BAR CHART
# ==================================================

with chart_left:

    with st.container(border=True, key="card_hourly_bar", height="stretch"):

        st.markdown("#### Hourly consumption")
        st.caption("The same hourly estimates, shown as bars.")

        if has_results:

            hourly_fig = px.bar(
                results,
                x="Hour",
                y=VALUE_COL,
                labels={
                    "Hour": "Hour",
                    VALUE_COL: "Consumption (Wh)"
                }
            )

            hourly_fig.update_traces(
                marker_color=colors["secondary"],
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Consumption: %{y:.2f} Wh"
                    "<extra></extra>"
                )
            )

            hourly_fig = style_chart(hourly_fig, colors, 300)

            hourly_fig.update_xaxes(tickmode="linear", dtick=3)

            st.plotly_chart(
                hourly_fig,
                width="stretch",
                config={"displayModeBar": False}
            )

        else:

            st.info("Generate a forecast to see hourly consumption.")


# ==================================================
# 10. WEEKDAY COMPARISON BAR CHART
# ==================================================

with chart_right:

    with st.container(border=True, key="card_weekday_bar", height="stretch"):

        st.markdown("#### Average consumption by weekday")
        st.caption(
            f"{result_date.strftime('%A')} is highlighted."
            if has_results
            else "Estimated average for each day of the week."
        )

        if weekday_data is not None:

            # Highlight the weekday of the current forecast.
            highlight_day = (
                result_date.strftime("%A") if has_results else None
            )
            # In light mode accent and secondary are the same green,
            # so fall back to the text color for contrast.
            highlight_color = (
                colors["accent"]
                if colors["accent"] != colors["secondary"]
                else colors["text"]
            )
            bar_colors = [
                highlight_color if day == highlight_day
                else colors["secondary"]
                for day in weekday_data["Day"]
            ]

            weekday_fig = px.bar(
                weekday_data,
                x="Day",
                y="Average Consumption (Wh)",
                labels={
                    "Day": "Day of the week",
                    "Average Consumption (Wh)": "Average (Wh)"
                }
            )

            weekday_fig.update_traces(
                marker_color=bar_colors,
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Estimated average: %{y:.2f} Wh"
                    "<extra></extra>"
                )
            )

            weekday_fig = style_chart(weekday_fig, colors, 300)

            st.plotly_chart(
                weekday_fig,
                width="stretch",
                config={"displayModeBar": False}
            )

        else:

            st.error(
                f"Unable to display weekday comparison: {weekday_error}"
            )


# ==================================================
# 11. DISCLAIMER
# ==================================================

st.markdown(
    "<p class='page-note'>All values are model-generated estimates based on "
    "historical hourly and weekday patterns. They are not actual measured "
    "consumption.</p>",
    unsafe_allow_html=True
)