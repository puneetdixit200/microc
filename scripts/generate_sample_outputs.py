from __future__ import annotations

from pathlib import Path
import sys

import matplotlib.pyplot as plt
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from weather_monitoring.paths import PROJECT_ROOT
from weather_monitoring.simulator import WeatherSimulator
from weather_monitoring.storage import WeatherStorage


IMAGE_DIR = PROJECT_ROOT / "docs" / "images"


def build_sample_data(samples: int = 80) -> pd.DataFrame:
    storage = WeatherStorage()
    storage.clear()
    simulator = WeatherSimulator(seed=24)

    for _ in range(samples):
        storage.save_reading(simulator.next_reading())

    readings = storage.fetch_readings(limit=samples)
    frame = pd.DataFrame(readings)
    frame["reading_no"] = range(1, len(frame) + 1)
    frame["alert_count"] = frame["alerts"].apply(len)
    return frame


def save_weather_trends(frame: pd.DataFrame) -> None:
    fig, axes = plt.subplots(3, 1, figsize=(11, 9), sharex=True)
    fig.suptitle("Simulated Weather Trend Output", fontsize=16, fontweight="bold")

    axes[0].plot(frame["reading_no"], frame["temperature_c"], color="#c2410c", label="Temperature (C)")
    axes[0].plot(frame["reading_no"], frame["humidity_percent"], color="#2563eb", label="Humidity (%)")
    axes[0].set_ylabel("Temp / Humidity")
    axes[0].legend(loc="upper left")
    axes[0].grid(alpha=0.25)

    axes[1].plot(frame["reading_no"], frame["pressure_hpa"], color="#2f8f83", label="Pressure (hPa)")
    axes[1].set_ylabel("Pressure")
    axes[1].legend(loc="upper left")
    axes[1].grid(alpha=0.25)

    axes[2].plot(frame["reading_no"], frame["wind_speed_kmph"], color="#7c3aed", label="Wind (km/h)")
    axes[2].plot(frame["reading_no"], frame["rainfall_mm"], color="#0891b2", label="Rainfall (mm)")
    axes[2].plot(frame["reading_no"], frame["air_quality_index"], color="#a16207", label="AQI")
    axes[2].set_xlabel("Reading Number")
    axes[2].set_ylabel("Value")
    axes[2].legend(loc="upper left")
    axes[2].grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "weather_trends.png", dpi=150)
    plt.close(fig)


def save_alert_summary(frame: pd.DataFrame) -> None:
    alert_names: dict[str, int] = {}
    for alerts in frame["alerts"]:
        for alert in alerts:
            alert_names[alert] = alert_names.get(alert, 0) + 1

    if not alert_names:
        alert_names["Normal"] = len(frame)

    names = list(alert_names.keys())
    counts = list(alert_names.values())
    colors = ["#b42318", "#c2410c", "#a16207", "#2563eb", "#7c3aed", "#2f8f83"][: len(names)]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(names, counts, color=colors)
    ax.set_title("Simulated Extreme Condition Alerts")
    ax.set_ylabel("Number of Alerts")
    ax.grid(axis="y", alpha=0.25)
    plt.xticks(rotation=25, ha="right")
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "alert_summary.png", dpi=150)
    plt.close(fig)


def save_dashboard_mock(frame: pd.DataFrame) -> None:
    latest = frame.iloc[-1]
    alerts = latest["alerts"] if latest["alerts"] else ["Normal Weather"]

    fig = plt.figure(figsize=(13, 8), facecolor="#f6f8fb")
    grid = fig.add_gridspec(4, 4, hspace=0.65, wspace=0.4)
    fig.suptitle("IoT Based Weather Monitoring System - Simulated Dashboard", fontsize=18, fontweight="bold")

    metrics = [
        ("Temperature", f"{latest['temperature_c']:.2f} C", "#c2410c"),
        ("Humidity", f"{latest['humidity_percent']:.2f} %", "#2563eb"),
        ("Pressure", f"{latest['pressure_hpa']:.2f} hPa", "#2f8f83"),
        ("AQI", f"{int(latest['air_quality_index'])}", "#a16207"),
    ]
    for idx, (label, value, color) in enumerate(metrics):
        ax = fig.add_subplot(grid[0, idx])
        ax.set_facecolor("#ffffff")
        ax.text(0.05, 0.72, label, fontsize=11, color="#334155", transform=ax.transAxes)
        ax.text(0.05, 0.28, value, fontsize=20, fontweight="bold", color=color, transform=ax.transAxes)
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor("#dde3ea")

    trend_ax = fig.add_subplot(grid[1:4, 0:3])
    trend_ax.set_facecolor("#ffffff")
    trend_ax.plot(frame["reading_no"], frame["temperature_c"], color="#c2410c", label="Temperature")
    trend_ax.plot(frame["reading_no"], frame["humidity_percent"], color="#2563eb", label="Humidity")
    trend_ax.plot(frame["reading_no"], frame["pressure_hpa"], color="#2f8f83", label="Pressure")
    trend_ax.set_title("Live Weather Trends")
    trend_ax.set_xlabel("Reading Number")
    trend_ax.grid(alpha=0.25)
    trend_ax.legend(loc="upper left")
    for spine in trend_ax.spines.values():
        spine.set_edgecolor("#dde3ea")

    alert_ax = fig.add_subplot(grid[1:3, 3])
    alert_ax.set_facecolor("#ffffff")
    alert_ax.text(0.08, 0.84, "Alert Panel", fontsize=13, fontweight="bold", transform=alert_ax.transAxes)
    alert_ax.text(0.08, 0.58, "\n".join(alerts), fontsize=11, color="#b42318", transform=alert_ax.transAxes)
    alert_ax.text(0.08, 0.22, "Cloud sync: Active\nStorage: SQLite + JSON", fontsize=10, transform=alert_ax.transAxes)
    alert_ax.set_xticks([])
    alert_ax.set_yticks([])
    for spine in alert_ax.spines.values():
        spine.set_edgecolor("#dde3ea")

    table_ax = fig.add_subplot(grid[3, 3])
    table_ax.set_facecolor("#ffffff")
    table_ax.text(0.08, 0.68, "Latest record", fontsize=12, fontweight="bold", transform=table_ax.transAxes)
    table_ax.text(
        0.08,
        0.22,
        f"Wind {latest['wind_speed_kmph']:.2f} km/h\nRain {latest['rainfall_mm']:.2f} mm",
        fontsize=10,
        transform=table_ax.transAxes,
    )
    table_ax.set_xticks([])
    table_ax.set_yticks([])
    for spine in table_ax.spines.values():
        spine.set_edgecolor("#dde3ea")

    fig.savefig(IMAGE_DIR / "dashboard_simulated.png", dpi=150)
    plt.close(fig)


def main() -> None:
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    frame = build_sample_data()
    save_weather_trends(frame)
    save_alert_summary(frame)
    save_dashboard_mock(frame)
    print(f"Generated sample outputs in {IMAGE_DIR}")


if __name__ == "__main__":
    main()
