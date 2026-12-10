
import streamlit as st
import pandas as pd
import plotly.express as px

from utils import (
    load_model,
    predict_day,
    get_weekday_profile,
    get_palette
)


# ==================================================
# 1. INITIALIZATION
# ==================================================

colors = get_palette()

try:
    bundle = load_model()
except Exception as e:
    st.error(f"Unable to load the prediction model: {e}")
    st.stop()


# ==================================================
# 2. CHART STYLING
# ==================================================

def style_chart(fig, height=340):

    fig.update_layout(
        template="none",
        paper_bgcolor=colors["card"],
        plot_bgcolor=colors["card"],
        font=dict(
            family="Arial",
            size=12,
            color=colors["text"]
        ),
        margin=dict(
            l=20,
            r=20,
            t=25,
            b=20
        ),
        height=height,
        hoverlabel=dict(
            bgcolor=colors["card"],
            font_color=colors["text"],
            bordercolor=colors["border"]
        ),
        xaxis=dict(
            title_font=dict(color=colors["text"]),
            tickfont=dict(color=colors["text"]),
            showgrid=False,
            showline=True,
            linecolor=colors["border"]
        ),
        yaxis=dict(
            title_font=dict(color=colors["text"]),
            tickfont=dict(color=colors["text"]),
            showgrid=True,
            gridcolor=colors["border"],
            zeroline=False,
            rangemode="tozero"
        )
    )

    return fig


# ==================================================
# 3. PAGE HEADER
# ==================================================

st.title("⚡ Daily Energy Calculator")

st.caption(
    "Generate and explore an estimated 24-hour "
    "appliance energy consumption profile."
)

st.divider()


# ==================================================
# 4. FORECAST CONFIGURATION
# ==================================================

left_col, right_col = st.columns(
    [1, 2.2],
    gap="medium"
)

with left_col:

    with st.container(border=True):

        st.subheader("📅 Forecast Date")

        selected_date = st.date_input(
            "Choose a date",
            value=pd.Timestamp.today().date(),
            key="calculate_date"
        )

        generate = st.button(
            "Generate Forecast",
            type="primary",
            use_container_width=True
        )

        st.caption("Forecast duration: 24 hours")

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
# 5. RETRIEVE SAVED FORECAST
# ==================================================

has_results = (
    "daily_results" in st.session_state
    and "result_date" in st.session_state
)

if has_results:

    results = st.session_state.daily_results
    result_date = st.session_state.result_date

    average = results[
        "Estimated Consumption (Wh)"
    ].mean()

    peak_index = results[
        "Estimated Consumption (Wh)"
    ].idxmax()

    lowest_index = results[
        "Estimated Consumption (Wh)"
    ].idxmin()

    peak_value = results.loc[
        peak_index,
        "Estimated Consumption (Wh)"
    ]

    lowest_value = results.loc[
        lowest_index,
        "Estimated Consumption (Wh)"
    ]

    peak_hour = results.loc[peak_index, "Hour"]
    lowest_hour = results.loc[lowest_index, "Hour"]


# ==================================================
# 6. LEFT SIDE: SUMMARY PANELS
# ==================================================

with left_col:

    # DAILY AVERAGE
    with st.container(border=True):

        st.caption("DAILY AVERAGE")

        if has_results:
            st.markdown(f"## {average:.2f} Wh")
        else:
            st.markdown("## —")

    # PEAK HOUR
    with st.container(border=True):

        st.caption("PEAK HOUR")

        if has_results:
            st.markdown(f"## {peak_hour}")
            st.caption(f"{peak_value:.2f} Wh")
        else:
            st.markdown("## —")

    # LOWEST HOUR
    with st.container(border=True):

        st.caption("LOWEST HOUR")

        if has_results:
            st.markdown(f"## {lowest_hour}")
            st.caption(f"{lowest_value:.2f} Wh")
        else:
            st.markdown("## —")


# ==================================================
# 7. RIGHT SIDE: MAIN HOURLY GRAPH
# ==================================================

with right_col:

    with st.container(border=True):

        st.subheader("📈 Hourly Energy Consumption")

        if has_results:

            st.caption(
                f"Estimated profile for "
                f"{result_date.strftime('%B %d, %Y')}"
            )

            fig = px.line(
                results,
                x="Hour",
                y="Estimated Consumption (Wh)",
                markers=True,
                labels={
                    "Hour": "Time of Day",
                    "Estimated Consumption (Wh)": "Consumption (Wh)"
                }
            )

            fig.update_traces(
                line=dict(
                    color=colors["accent"],
                    width=3
                ),
                marker=dict(
                    size=7,
                    color=colors["secondary"]
                ),
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Estimated Consumption: %{y:.2f} Wh"
                    "<extra></extra>"
                )
            )

            fig = style_chart(fig, 580)

            fig.update_xaxes(
                tickmode="linear",
                dtick=2
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:

            st.info(
                "Select a date and generate a forecast "
                "to display your hourly consumption graph."
            )


# ==================================================
# 8. CONSUMPTION ANALYSIS
# ==================================================

st.divider()

st.subheader("Consumption Analysis")

chart_left, chart_right = st.columns(2, gap="medium")


# ==================================================
# 9. HOURLY CONSUMPTION BAR CHART
# ==================================================

with chart_left:

    with st.container(border=True):

        st.subheader("Hourly Consumption")

        if has_results:

            hourly_fig = px.bar(
                results,
                x="Hour",
                y="Estimated Consumption (Wh)",
                labels={
                    "Hour": "Hour",
                    "Estimated Consumption (Wh)": "Consumption (Wh)"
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

            hourly_fig = style_chart(hourly_fig, 320)

            hourly_fig.update_xaxes(
                tickmode="linear",
                dtick=3
            )

            st.plotly_chart(
                hourly_fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:

            st.caption(
                "Generate a forecast to display hourly consumption."
            )


# ==================================================
# 10. WEEKDAY COMPARISON BAR CHART
# ==================================================

with chart_right:

    with st.container(border=True):

        st.subheader("Average Consumption by Weekday")

        try:

            weekday_data = get_weekday_profile(bundle)

            weekday_fig = px.bar(
                weekday_data,
                x="Day",
                y="Average Consumption (Wh)",
                labels={
                    "Day": "Day of the Week",
                    "Average Consumption (Wh)": "Average (Wh)"
                }
            )

            weekday_fig.update_traces(
                marker_color=colors["accent"],
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Estimated Average: %{y:.2f} Wh"
                    "<extra></extra>"
                )
            )

            weekday_fig = style_chart(weekday_fig, 320)

            st.plotly_chart(
                weekday_fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        except Exception as e:

            st.error(
                f"Unable to display weekday comparison: {e}"
            )


# ==================================================
# 11. DOWNLOAD FORECAST
# ==================================================

if has_results:

    with st.container(border=True):

        st.subheader("Download Forecast")

        st.write(
            "Export the hourly estimates for your selected date."
        )

        csv = results.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download CSV",
            data=csv,
            file_name=f"energy_forecast_{result_date}.csv",
            mime="text/csv"
        )


# ==================================================
# 12. DISCLAIMER
# ==================================================

st.caption(
    "Note: All values are model-generated estimates based on "
    "historical hourly and weekday patterns. They are not "
    "actual measured consumption."
)
