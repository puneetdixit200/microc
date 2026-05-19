# Project Questions and Answers

Use these questions for viva preparation, report discussion, and project presentation practice.

## Basic Questions

### 1. What is the title of this project?

IoT Based Weather Monitoring System Using Software Simulation.

### 2. What is the main objective?

The objective is to simulate an IoT weather station without hardware. The system generates weather data, stores it, syncs it to a cloud-like file, displays charts, and raises alerts.

### 3. Why did you make it software-only?

The project avoids hardware dependency. Students can demonstrate the IoT workflow even when sensors, microcontrollers, or cloud accounts are unavailable.

### 4. Which language and tools does the project use?

The project uses Python, Streamlit, SQLite, JSON, Plotly, Matplotlib, and pytest.

### 5. Does this project need Arduino or NodeMCU?

No. The project runs completely on a laptop. Arduino or NodeMCU can be added later if real sensor readings are needed.

## IoT Concept Questions

### 6. Where is the IoT device in this project?

The virtual IoT device is the Python `WeatherSimulator`. It behaves like a sensor node by generating readings at intervals.

### 7. Where is the cloud in this project?

The cloud is simulated by `data/weather_cloud.json`. It stores synced readings in a format similar to a simple cloud database export.

### 8. Why use a JSON file as cloud simulation?

JSON is easy to read, easy to explain, and common in web APIs. It lets students show cloud syncing without creating a Firebase or ThingSpeak account.

### 9. Can this project connect to real cloud services?

Yes. The JSON sync layer can be replaced with Firebase, ThingSpeak, MQTT, Supabase, or any REST API.

### 10. What is the full data flow?

The simulator generates data. The storage module saves it in SQLite. The same data gets mirrored to JSON. The dashboard reads the stored data and displays charts and alerts.

## Technical Questions

### 11. What parameters are simulated?

The project simulates temperature, humidity, pressure, wind speed, rainfall, light intensity, and air quality index.

### 12. How does the simulator generate realistic data?

The simulator starts with normal weather values and changes them gradually. It uses random variation and simple wave patterns so readings do not jump without reason.

### 13. Why use SQLite?

SQLite stores data in a local database file and needs no server. It works well for a student project because setup is simple.

### 14. What table stores the readings?

The SQLite database contains a `readings` table. It stores timestamp, device ID, sensor values, and alerts.

### 15. Why use Streamlit?

Streamlit creates a web dashboard from Python code with little setup. It helps students build charts and controls without writing a full frontend and backend.

### 16. How does real-time updating work?

The dashboard can generate a new reading and rerun after a selected interval. This simulates live sensor updates.

### 17. How are alerts generated?

The system compares each reading with fixed thresholds. If a value crosses a threshold, the system adds an alert label.

### 18. What are the alert thresholds?

- Temperature `>= 40 C`: High Temperature
- Humidity `>= 90%`: High Humidity
- Pressure `<= 990 hPa`: Low Pressure
- Wind speed `>= 50 km/h`: High Wind
- Rainfall `>= 25 mm`: Heavy Rainfall
- AQI `>= 150`: Poor Air Quality

### 19. What happens when no alert exists?

The dashboard displays a normal weather status.

### 20. How can you prove data is stored?

Run the simulation and open `data/weather_cloud.json`. You can also inspect `data/weather.db` using any SQLite viewer.

## Code Questions

### 21. What does `WeatherReading` do?

`WeatherReading` is a dataclass. It stores one complete weather record.

### 22. What does `WeatherSimulator.next_reading()` do?

It generates one new simulated weather record and attaches alerts to it.

### 23. What does `detect_alerts()` do?

It checks one reading against the alert thresholds and returns a list of alert names.

### 24. What does `WeatherStorage.save_reading()` do?

It inserts the reading into SQLite and then updates the JSON cloud mirror.

### 25. What does `WeatherStorage.fetch_readings()` do?

It reads recent records from SQLite and returns them as dictionaries that the dashboard can display.

### 26. What does `run_simulation.py` do?

It generates readings from the command line. It helps create demo data before opening the dashboard.

### 27. What does `scripts/generate_sample_outputs.py` do?

It creates sample charts and dashboard images for the report.

## Testing Questions

### 28. What tests are included?

The tests check weather value ranges, alert detection, SQLite storage, and JSON cloud sync.

### 29. How do you run tests?

Run:

```powershell
python -m pytest -v
```

### 30. Why are tests useful in this project?

Tests prove that the simulator creates valid readings and that the storage layer saves and syncs data correctly.

## Presentation Questions

### 31. How will you explain the project in one minute?

This is a software-only IoT weather monitoring system. It simulates sensor readings, stores them in SQLite, syncs them to a JSON cloud file, and displays live weather trends on a Streamlit dashboard. It also raises alerts when weather conditions become extreme.

### 32. What is the main advantage of this project?

The main advantage is that it demonstrates the full IoT workflow without requiring hardware.

### 33. What makes this project suitable for 4th semester CSE?

It covers Python programming, databases, data visualization, IoT concepts, modular design, and testing. The scope is practical for a mini project.

### 34. What is the expected output?

The expected output is a dashboard with live readings, charts, cloud sync status, latest data table, and alert messages.

### 35. How is this different from a normal weather app?

A normal weather app fetches data from an external API. This project simulates the IoT data source and shows the internal flow from sensing to storage to dashboard.

## Limitation and Future Scope Questions

### 36. What are the limitations?

The data is simulated, the cloud layer is local JSON, and the dashboard runs on the local machine.

### 37. How can you convert this into a hardware project?

Replace `WeatherSimulator` with code that reads from real sensors through Arduino, ESP32, or NodeMCU. Keep the storage and dashboard layers.

### 38. Which real sensors can be used later?

DHT11 or DHT22 for temperature and humidity, BMP180 or BME280 for pressure, MQ135 for air quality, a rain sensor for rainfall, and an LDR for light.

### 39. Which real cloud platforms can be used later?

Firebase, ThingSpeak, MQTT broker, Supabase, AWS IoT, or Azure IoT Hub.

### 40. What features can be added in future?

Future features can include login, email alerts, SMS alerts, CSV export, real cloud sync, hardware sensor support, and weather prediction.

## Tough Viva Questions

### 41. If there is no hardware, why call it microcontroller project?

The project simulates the microcontroller role in software. It focuses on the logic a microcontroller system would perform: reading sensor values, formatting data, syncing data, and triggering alerts.

### 42. Is simulated data useful?

Yes. Simulated data helps test the complete software pipeline before hardware integration. Real IoT products also use simulation during early development.

### 43. What part would change if real hardware is added?

Only the simulator module needs replacement. The database, JSON/cloud sync idea, dashboard, charts, and alerts can remain the same.

### 44. Why not store data only in JSON?

SQLite handles structured history better and supports reliable queries. JSON is used separately to explain cloud sync.

### 45. Why not store data only in SQLite?

SQLite works as local storage. The JSON file demonstrates how data can be sent to a cloud-like destination.

### 46. What happens if the system generates extreme values?

The dashboard shows alert names in the alert panel, and the same alert list gets stored with the reading.

### 47. How do you know the dashboard uses stored data?

The dashboard reads records through `WeatherStorage.fetch_readings()`, which loads data from SQLite.

### 48. Can two devices be simulated?

Yes. Create another `WeatherSimulator` with a different `device_id`. The storage table already has a `device_id` column.

### 49. Can the project run offline?

Yes, after dependency installation. It does not need an internet connection to run the simulator, database, JSON sync, or dashboard.

### 50. What is the conclusion?

The project demonstrates the complete IoT weather monitoring workflow in software. It helps students learn IoT architecture, data storage, visualization, and alerts before using real hardware.

