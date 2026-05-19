# IoT Weather Monitoring Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a software-only IoT weather monitoring system with simulated sensor data, live dashboard updates, local storage, cloud-like JSON sync, alerts, screenshots, and complete mini-project documentation.

**Architecture:** A Python simulator produces weather readings. A storage module persists readings to SQLite and mirrors them to JSON as a simulated cloud endpoint. Streamlit renders a no-hardware dashboard with auto-refresh controls, charts, alert panels, and sync status.

**Tech Stack:** Python 3.10+, Streamlit, pandas, Plotly, SQLite, JSON, pytest, matplotlib.

---

### File Structure

- Create `weather_monitoring/__init__.py` to expose the package.
- Create `weather_monitoring/paths.py` for default `data/` paths.
- Create `weather_monitoring/simulator.py` for reading generation and alerts.
- Create `weather_monitoring/storage.py` for SQLite and JSON cloud mirror persistence.
- Create `app.py` for the Streamlit dashboard.
- Create `run_simulation.py` for command-line sample data generation.
- Create `scripts/generate_sample_outputs.py` for seeded demo screenshots.
- Create `tests/test_simulator.py` for simulator and alert tests.
- Create `tests/test_storage.py` for persistence and cloud-sync tests.
- Create `README.md`, `REPORT.md`, `.gitignore`, and `requirements.txt`.

### Task 1: Simulator Tests

**Files:**
- Create: `tests/test_simulator.py`
- Create later: `weather_monitoring/simulator.py`

- [ ] **Step 1: Write failing tests**

```python
from weather_monitoring.simulator import WeatherSimulator, detect_alerts


def test_generated_reading_has_expected_fields_and_ranges():
    simulator = WeatherSimulator(seed=7)
    reading = simulator.next_reading()

    assert 15.0 <= reading.temperature_c <= 45.0
    assert 20.0 <= reading.humidity_percent <= 95.0
    assert 970.0 <= reading.pressure_hpa <= 1045.0
    assert 0.0 <= reading.wind_speed_kmph <= 80.0
    assert 0.0 <= reading.rainfall_mm <= 50.0
    assert 0 <= reading.light_lux <= 120000
    assert 0 <= reading.air_quality_index <= 500
    assert reading.alerts == detect_alerts(reading)


def test_detect_alerts_flags_extreme_conditions():
    simulator = WeatherSimulator(seed=1)
    reading = simulator.next_reading()
    reading.temperature_c = 42.0
    reading.humidity_percent = 92.0
    reading.pressure_hpa = 982.0
    reading.wind_speed_kmph = 55.0
    reading.air_quality_index = 180

    assert "High Temperature" in detect_alerts(reading)
    assert "High Humidity" in detect_alerts(reading)
    assert "Low Pressure" in detect_alerts(reading)
    assert "High Wind" in detect_alerts(reading)
    assert "Poor Air Quality" in detect_alerts(reading)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_simulator.py -v`

Expected: FAIL because `weather_monitoring.simulator` does not exist yet.

- [ ] **Step 3: Implement simulator**

Create a dataclass named `WeatherReading`, a `WeatherSimulator.next_reading()` method, and a `detect_alerts()` function.

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_simulator.py -v`

Expected: PASS.

### Task 2: Storage Tests

**Files:**
- Create: `tests/test_storage.py`
- Create later: `weather_monitoring/storage.py`

- [ ] **Step 1: Write failing tests**

```python
import json
from weather_monitoring.simulator import WeatherSimulator
from weather_monitoring.storage import WeatherStorage


def test_storage_saves_readings_and_cloud_snapshot(tmp_path):
    db_path = tmp_path / "weather.db"
    cloud_path = tmp_path / "cloud.json"
    storage = WeatherStorage(db_path=db_path, cloud_path=cloud_path)
    reading = WeatherSimulator(seed=4).next_reading()

    storage.save_reading(reading)
    rows = storage.fetch_readings(limit=5)

    assert len(rows) == 1
    assert rows[0]["temperature_c"] == reading.temperature_c
    payload = json.loads(cloud_path.read_text(encoding="utf-8"))
    assert payload["device_id"] == reading.device_id
    assert payload["total_records"] == 1
    assert payload["readings"][0]["temperature_c"] == reading.temperature_c
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_storage.py -v`

Expected: FAIL because `weather_monitoring.storage` does not exist yet.

- [ ] **Step 3: Implement storage**

Create `WeatherStorage` with `save_reading()`, `fetch_readings()`, and `cloud_status()` methods.

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_storage.py -v`

Expected: PASS.

### Task 3: Dashboard and Scripts

**Files:**
- Create: `app.py`
- Create: `run_simulation.py`
- Create: `scripts/generate_sample_outputs.py`
- Create: `requirements.txt`

- [ ] **Step 1: Build Streamlit dashboard**

Use `WeatherSimulator` and `WeatherStorage` to generate live readings when the user enables simulation. Render KPI metrics, Plotly trend charts, alert messages, and cloud sync status.

- [ ] **Step 2: Add CLI generator**

Use `argparse` to generate a configurable number of sample readings into the same SQLite and JSON files.

- [ ] **Step 3: Add sample output generator**

Use seeded data and matplotlib to create documentation images in `docs/images/`.

- [ ] **Step 4: Smoke check scripts**

Run: `python run_simulation.py --samples 5 --interval 0`

Expected: command exits successfully and writes `data/weather.db` plus `data/weather_cloud.json`.

### Task 4: Documentation

**Files:**
- Create: `README.md`
- Create: `REPORT.md`
- Create: `.gitignore`

- [ ] **Step 1: README**

Include setup commands, run commands, test commands, folder structure, and a beginner troubleshooting section.

- [ ] **Step 2: Report**

Include abstract, objectives, system architecture diagram, flowchart, algorithm, source code overview, module explanations, simulated screenshots, applications, future scope, and conclusion.

### Task 5: Verification and Publish

**Files:**
- Modify generated data and images as needed.

- [ ] **Step 1: Run all tests**

Run: `python -m pytest -v`

Expected: all tests pass.

- [ ] **Step 2: Generate sample outputs**

Run: `python scripts/generate_sample_outputs.py`

Expected: `docs/images/weather_trends.png`, `docs/images/alert_summary.png`, and `docs/images/dashboard_simulated.png` exist.

- [ ] **Step 3: Check repository status**

Run: `git status --short`

Expected: only intentional project files are listed.

- [ ] **Step 4: Commit and push**

Run:

```bash
git add .
git commit -m "Add software-only IoT weather monitoring project"
git push origin main
```

