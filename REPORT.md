# IoT Based Weather Monitoring System

## Mini Project Report

**Course:** 4th Semester CSE Microcontroller Mini Project  
**Project Type:** Fully software-based simulation  
**Hardware Required:** None  
**Technology Used:** Python, Streamlit, SQLite, JSON, Plotly, Matplotlib, pytest

## Abstract

This project implements an IoT based weather monitoring system using software simulation only. Instead of using physical sensors and a microcontroller board, the system creates virtual sensor readings for temperature, humidity, pressure, wind speed, rainfall, light intensity, and air quality. The data is stored in a local SQLite database and also synced to a JSON file that represents a cloud server. A Streamlit dashboard displays live readings, charts, cloud sync status, and alerts for extreme conditions.

The project is suitable for a classroom mini-project demonstration because it shows the complete IoT workflow: sensing, data transfer, cloud-like storage, visualization, and alert generation without requiring hardware.

## Objectives

- Simulate weather sensor data without hardware.
- Update readings in real time through a dashboard.
- Store readings in a local database.
- Sync readings to a cloud-like JSON file.
- Visualize weather trends using charts.
- Detect and display alerts for extreme conditions.
- Provide beginner-friendly setup and execution steps.

## Existing Problem

Traditional weather monitoring projects require sensors such as DHT11, BMP180, rain sensors, and a Wi-Fi enabled microcontroller such as NodeMCU or ESP32. For many students, hardware availability, wiring issues, sensor calibration, and cloud setup become blockers. This project removes those blockers by simulating the entire IoT pipeline in software.

## Proposed System

The proposed system uses a virtual IoT device named `SIM-WEATHER-001`. It periodically generates weather readings and saves them into SQLite. After each database insert, the same data is written to `data/weather_cloud.json`. This JSON file acts as a simple cloud simulation, similar to how Firebase or ThingSpeak would store IoT readings. The dashboard reads from the database and displays the latest values, trend charts, and alerts.

## System Architecture Diagram

```mermaid
flowchart LR
    A[Virtual IoT Weather Node] --> B[Weather Data Generator]
    B --> C[SQLite Local Database]
    B --> D[JSON Cloud Sync File]
    C --> E[Streamlit Dashboard]
    D --> E
    E --> F[Live Metrics]
    E --> G[Weather Trend Charts]
    E --> H[Extreme Condition Alerts]
```

## Flowchart

```mermaid
flowchart TD
    Start([Start]) --> Init[Initialize simulator and storage]
    Init --> Generate[Generate virtual sensor data]
    Generate --> Store[Store reading in SQLite]
    Store --> Sync[Update JSON cloud mirror]
    Sync --> Check{Extreme condition?}
    Check -- Yes --> Alert[Display alert]
    Check -- No --> Normal[Display normal status]
    Alert --> Chart[Refresh charts]
    Normal --> Chart
    Chart --> Wait[Wait for next refresh]
    Wait --> Generate
```

## Algorithm

1. Start the application.
2. Initialize the virtual weather simulator.
3. Initialize SQLite database and JSON cloud file paths.
4. Generate a simulated sensor reading.
5. Clamp each reading to realistic weather ranges.
6. Check the reading against alert thresholds.
7. Save the reading in SQLite.
8. Write the latest dataset to the JSON cloud mirror.
9. Fetch recent readings for the dashboard.
10. Display metrics, trend charts, alerts, and cloud sync status.
11. Repeat the process when live updates are enabled.

## Alert Thresholds

| Parameter | Alert | Threshold |
| --- | --- | --- |
| Temperature | High Temperature | `>= 40 C` |
| Humidity | High Humidity | `>= 90%` |
| Pressure | Low Pressure | `<= 990 hPa` |
| Wind Speed | High Wind | `>= 50 km/h` |
| Rainfall | Heavy Rainfall | `>= 25 mm` |
| Air Quality Index | Poor Air Quality | `>= 150` |

## Modules

### `weather_monitoring/simulator.py`

This module simulates the virtual IoT weather device. It contains:

- `WeatherReading`: dataclass for one weather record.
- `WeatherSimulator`: generates smooth, realistic readings.
- `detect_alerts`: checks readings against extreme-condition thresholds.

### `weather_monitoring/storage.py`

This module handles data persistence. It contains:

- SQLite table creation.
- Reading insertion.
- Recent reading retrieval.
- JSON cloud mirror generation.
- Cloud sync status reporting.

### `app.py`

This is the Streamlit dashboard. It contains:

- Sidebar simulation controls.
- Live update toggle.
- Latest value metrics.
- Trend charts using Plotly.
- Alert panel.
- Cloud sync status panel.
- Latest readings table.

### `run_simulation.py`

This command-line script generates sample readings without opening the dashboard. It is useful before a demonstration.

Example:

```powershell
python run_simulation.py --samples 50 --interval 0 --clear
```

### `scripts/generate_sample_outputs.py`

This script creates simulated output screenshots for the report:

- Weather trend chart.
- Alert summary chart.
- Dashboard mock screenshot.

## Source Code

The complete source code is included in the repository:

| File | Purpose |
| --- | --- |
| `app.py` | Dashboard UI and real-time simulation controls |
| `run_simulation.py` | CLI data generation |
| `weather_monitoring/simulator.py` | Sensor simulation and alert logic |
| `weather_monitoring/storage.py` | SQLite and JSON cloud sync |
| `scripts/generate_sample_outputs.py` | Report screenshot generation |
| `tests/test_simulator.py` | Simulator unit tests |
| `tests/test_storage.py` | Storage unit tests |

Important simulator flow:

```python
reading = WeatherSimulator(seed=24).next_reading()
storage = WeatherStorage()
storage.save_reading(reading)
```

Important cloud sync idea:

```python
payload = {
    "cloud_provider": "Simulated Firebase/ThingSpeak Cloud",
    "total_records": storage.count_readings(),
    "latest_reading": latest,
    "readings": readings,
}
```

## Output Screenshots

### Simulated Dashboard

![Simulated dashboard output](docs/images/dashboard_simulated.png)

### Weather Trends

![Weather trend chart](docs/images/weather_trends.png)

### Alert Summary

![Alert summary chart](docs/images/alert_summary.png)

## Testing

The project includes automated tests using pytest.

Run:

```powershell
python -m pytest -v
```

Test coverage includes:

- Weather reading field ranges.
- Alert detection.
- SQLite insert and fetch.
- JSON cloud mirror content.

## Applications

- College mini-project demonstration.
- IoT workflow teaching without hardware.
- Weather dashboard prototype.
- Data visualization practice.
- Cloud synchronization concept demonstration.
- Alert system demonstration for environmental monitoring.

## Advantages

- No hardware cost.
- No wiring or sensor calibration.
- Easy to run on a laptop.
- Works offline after dependencies are installed.
- Demonstrates the complete IoT data pipeline.
- Beginner-friendly code structure.

## Limitations

- Data is simulated, not measured from the real environment.
- JSON cloud sync is a local simulation, not a real internet cloud service.
- Alert thresholds are fixed in code.
- The dashboard runs locally, not as a public web deployment.

## Future Scope

- Connect real DHT11, BMP280, rain, and air quality sensors.
- Replace JSON cloud sync with Firebase, ThingSpeak, or MQTT.
- Add user login for dashboard access.
- Add email or SMS alerts.
- Deploy the dashboard to a cloud server.
- Add machine learning for weather prediction.
- Export historical data as CSV or PDF reports.

## Conclusion

This project demonstrates an IoT based weather monitoring system completely through software. It covers the main concepts expected in an IoT and microcontroller mini project: simulated sensing, storage, cloud-like synchronization, visualization, and alert generation. Because it does not depend on physical components, it is easy to run, explain, and demonstrate in a classroom environment.

