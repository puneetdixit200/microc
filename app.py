from __future__ import annotations

import time

import pandas as pd
import plotly.express as px
import streamlit as st

from weather_monitoring.simulator import WeatherSimulator
from weather_monitoring.storage import WeatherStorage


st.set_page_config(page_title="IoT Weather Monitoring System", layout="wide")

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.5rem;
    }
    .metric-panel {
        border: 1px solid #dde3ea;
        border-radius: 6px;
        padding: 0.75rem 0.85rem;
        background: #ffffff;
    }
    .cloud-box {
        border-left: 4px solid #2f8f83;
        background: #f5faf8;
        padding: 0.8rem 1rem;
        border-radius: 6px;
    }
    .alert-box {
        border-left: 4px solid #b42318;
        background: #fff7f5;
        padding: 0.8rem 1rem;
        border-radius: 6px;
    }
    .ok-box {
        border-left: 4px solid #2f8f83;
        background: #f5faf8;
        padding: 0.8rem 1rem;
        border-radius: 6px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def get_storage() -> WeatherStorage:
    return WeatherStorage()


if "simulator" not in st.session_state:
    st.session_state.simulator = WeatherSimulator()

storage = get_storage()

with st.sidebar:
    st.header("Simulation")
    run_live = st.toggle("Live updates", value=False)
    refresh_seconds = st.slider("Refresh interval", min_value=1, max_value=10, value=2)
    sample_limit = st.slider("Records shown", min_value=20, max_value=300, value=100, step=20)
    generate_one = st.button("Generate reading", width="stretch")
    reset_data = st.button("Reset data", width="stretch")

    st.divider()
    st.caption("Storage")
    st.write(f"SQLite rows: {storage.count_readings()}")
    st.write(f"Cloud file: `{storage.cloud_path.name}`")

if reset_data:
    storage.clear()
    st.success("Stored readings cleared.")

if generate_one or run_live:
    storage.save_reading(st.session_state.simulator.next_reading())

readings = storage.fetch_readings(limit=sample_limit)
df = pd.DataFrame(readings)

st.title("IoT Based Weather Monitoring System")
st.caption("Software-only simulation with local database storage and JSON cloud sync")

if df.empty:
    st.info("No weather readings yet. Generate one reading or run `python run_simulation.py --samples 50 --interval 0`.")
else:
    latest = df.iloc[-1]

    metric_cols = st.columns(4)
    metric_cols[0].metric("Temperature", f"{latest['temperature_c']:.2f} C")
    metric_cols[1].metric("Humidity", f"{latest['humidity_percent']:.2f} %")
    metric_cols[2].metric("Pressure", f"{latest['pressure_hpa']:.2f} hPa")
    metric_cols[3].metric("AQI", f"{int(latest['air_quality_index'])}")

    metric_cols = st.columns(4)
    metric_cols[0].metric("Wind Speed", f"{latest['wind_speed_kmph']:.2f} km/h")
    metric_cols[1].metric("Rainfall", f"{latest['rainfall_mm']:.2f} mm")
    metric_cols[2].metric("Light", f"{int(latest['light_lux'])} lux")
    metric_cols[3].metric("Records", f"{len(df)} shown")

    left, right = st.columns([2, 1])

    with left:
        trend_df = df.copy()
        trend_df["reading_no"] = range(1, len(trend_df) + 1)
        long_df = trend_df.melt(
            id_vars=["reading_no"],
            value_vars=["temperature_c", "humidity_percent", "pressure_hpa"],
            var_name="parameter",
            value_name="value",
        )
        fig = px.line(
            long_df,
            x="reading_no",
            y="value",
            color="parameter",
            markers=True,
            title="Weather Trends",
        )
        fig.update_layout(legend_title_text="", margin=dict(l=20, r=20, t=45, b=20))
        st.plotly_chart(fig, width="stretch")

        rain_wind_df = trend_df.melt(
            id_vars=["reading_no"],
            value_vars=["wind_speed_kmph", "rainfall_mm", "air_quality_index"],
            var_name="parameter",
            value_name="value",
        )
        fig2 = px.line(
            rain_wind_df,
            x="reading_no",
            y="value",
            color="parameter",
            markers=True,
            title="Wind, Rainfall, and AQI",
        )
        fig2.update_layout(legend_title_text="", margin=dict(l=20, r=20, t=45, b=20))
        st.plotly_chart(fig2, width="stretch")

    with right:
        alerts = latest["alerts"]
        if alerts:
            st.markdown(
                "<div class='alert-box'><strong>Extreme Condition Alert</strong><br>"
                + "<br>".join(alerts)
                + "</div>",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                "<div class='ok-box'><strong>Normal Weather</strong><br>No extreme condition detected.</div>",
                unsafe_allow_html=True,
            )

        cloud = storage.cloud_status()
        st.markdown(
            f"""
            <div class='cloud-box'>
                <strong>Cloud Sync Simulation</strong><br>
                Provider: Simulated Firebase/ThingSpeak Cloud<br>
                Synced records: {cloud["total_records"]}<br>
                Last sync UTC: {cloud["last_sync_utc"]}<br>
                Path: {cloud["path"]}
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.subheader("Latest Readings")
        st.dataframe(
            df.tail(10)[
                [
                    "timestamp",
                    "temperature_c",
                    "humidity_percent",
                    "pressure_hpa",
                    "wind_speed_kmph",
                    "rainfall_mm",
                    "air_quality_index",
                    "alerts",
                ]
            ],
            width="stretch",
            hide_index=True,
        )

if run_live:
    time.sleep(refresh_seconds)
    st.rerun()
