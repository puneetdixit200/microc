# IoT Based Weather Monitoring System

Software-only 4th semester CSE mini project for simulating an IoT weather monitoring system without Arduino boards, sensors, or any physical hardware.

## What This Project Does

- Generates simulated weather readings for temperature, humidity, pressure, wind speed, rainfall, light intensity, and air quality.
- Stores data in a local SQLite database.
- Mirrors readings into a JSON file that behaves like a simple cloud sync layer.
- Shows real-time dashboard updates using Streamlit.
- Displays weather trend charts and extreme-condition alerts.
- Includes a full report, architecture diagram, flowchart, algorithm, tests, and simulated output screenshots.

## Project Structure

```text
microc/
  app.py                              Streamlit live dashboard
  run_simulation.py                   Command-line data generator
  weather_monitoring/
    simulator.py                      Simulated IoT sensor readings and alerts
    storage.py                        SQLite database and JSON cloud sync
    paths.py                          Shared project paths
  scripts/
    generate_sample_outputs.py        Generates report screenshots and sample data
  tests/
    test_simulator.py                 Simulator tests
    test_storage.py                   Storage tests
  docs/images/                        Simulated output screenshots
  docs/PITCH_GUIDE.md                 Presentation and project pitch help
  docs/PROJECT_QA.md                  Viva questions and answers
  REPORT.md                           Full mini-project report
  requirements.txt                    Python dependencies
```

## Documentation For Presentation

- [Full project report](REPORT.md)
- [Project understanding and pitch guide](docs/PITCH_GUIDE.md)
- [Project questions and answers](docs/PROJECT_QA.md)

## Requirements

- Python 3.10 or newer
- Internet once for installing Python packages
- No physical components
- No Arduino board
- No external cloud account

## Beginner Setup

Open PowerShell in the project folder:

```powershell
cd C:\Users\mrpun\source\repos\microc
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run The Project

Generate sample weather data first:

```powershell
python run_simulation.py --samples 50 --interval 0 --clear
```

Start the dashboard:

```powershell
streamlit run app.py
```

Open the local URL shown by Streamlit, usually:

```text
http://localhost:8501
```

Use the sidebar to generate one reading or enable live updates.

## Generate Report Screenshots

```powershell
python scripts/generate_sample_outputs.py
```

This creates:

- `docs/images/weather_trends.png`
- `docs/images/alert_summary.png`
- `docs/images/dashboard_simulated.png`

## Run Tests

```powershell
python -m pytest -v
```

Expected result: all tests pass.

## Data Storage

Runtime files are created automatically:

- SQLite database: `data/weather.db`
- Simulated cloud JSON: `data/weather_cloud.json`

The database is ignored by Git because it changes every time the project runs. The JSON file can be opened in any text editor to demonstrate cloud-like syncing.

## Troubleshooting

If `streamlit` is not recognized, run:

```powershell
python -m streamlit run app.py
```

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

If the dashboard is empty, generate sample data:

```powershell
python run_simulation.py --samples 50 --interval 0 --clear
```

## Mini Project Title

IoT Based Weather Monitoring System Using Software Simulation
