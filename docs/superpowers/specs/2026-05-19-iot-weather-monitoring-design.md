# IoT Weather Monitoring System Design

## Goal

Build a fully software-based IoT weather monitoring mini project for a 4th semester CSE demonstration. The system simulates sensor readings, stores them locally, mirrors them to a JSON "cloud" file, visualizes live trends, and raises alerts for extreme weather conditions.

## Chosen Approach

Use Python with a Streamlit dashboard. Python keeps setup simple for beginners, Streamlit provides a live web dashboard without custom backend code, SQLite provides local storage, and a JSON file simulates cloud synchronization.

## Architecture

The project has four runtime layers:

1. Weather simulator generates temperature, humidity, pressure, wind speed, rainfall, light intensity, and air quality readings.
2. Storage layer writes each reading to SQLite and mirrors the latest dataset to a JSON cloud file.
3. Dashboard layer reads stored data and displays metrics, charts, cloud-sync status, and alerts.
4. Utility scripts create sample demo data and simulated screenshots for documentation.

```mermaid
flowchart LR
    A[Weather Simulator] --> B[SQLite Local Database]
    A --> C[JSON Cloud Mirror]
    B --> D[Streamlit Dashboard]
    C --> D
    D --> E[Charts and Alerts]
```

## Data Flow

```mermaid
flowchart TD
    Start([Start]) --> Load[Load last known weather state]
    Load --> Generate[Generate simulated sensor reading]
    Generate --> Validate[Round and validate reading fields]
    Validate --> StoreDB[Save to SQLite]
    StoreDB --> Sync[Update JSON cloud mirror]
    Sync --> Alert{Extreme condition?}
    Alert -- Yes --> ShowAlert[Display alert on dashboard]
    Alert -- No --> Charts[Refresh charts]
    ShowAlert --> Charts
    Charts --> Wait[Wait for refresh interval]
    Wait --> Generate
```

## Modules

- `weather_monitoring/simulator.py` owns deterministic weather generation and alert classification.
- `weather_monitoring/storage.py` owns SQLite persistence and JSON cloud synchronization.
- `weather_monitoring/paths.py` centralizes default data paths.
- `app.py` provides the live Streamlit dashboard.
- `run_simulation.py` generates sample readings without opening the dashboard.
- `scripts/generate_sample_outputs.py` creates seeded demo data and documentation images.
- `tests/` verifies simulator and storage behavior.

## Error Handling

The storage layer creates missing folders automatically. SQLite initialization is idempotent. JSON cloud sync writes a complete snapshot so a beginner can inspect the simulated cloud state directly. The dashboard handles an empty database by offering a sample data generation command.

## Testing

Automated tests cover:

- Stable reading schema and realistic ranges.
- Alert detection for high temperature, high humidity, low pressure, high wind, and unhealthy air quality.
- SQLite insertion and retrieval.
- JSON cloud mirror contents.

