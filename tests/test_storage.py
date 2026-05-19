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

