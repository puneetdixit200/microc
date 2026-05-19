from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
from typing import Any

from weather_monitoring.paths import DEFAULT_CLOUD_PATH, DEFAULT_DB_PATH
from weather_monitoring.simulator import WeatherReading


class WeatherStorage:
    def __init__(self, db_path: str | Path = DEFAULT_DB_PATH, cloud_path: str | Path = DEFAULT_CLOUD_PATH) -> None:
        self.db_path = Path(db_path)
        self.cloud_path = Path(cloud_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.cloud_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize_database()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def _initialize_database(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS readings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    device_id TEXT NOT NULL,
                    temperature_c REAL NOT NULL,
                    humidity_percent REAL NOT NULL,
                    pressure_hpa REAL NOT NULL,
                    wind_speed_kmph REAL NOT NULL,
                    rainfall_mm REAL NOT NULL,
                    light_lux INTEGER NOT NULL,
                    air_quality_index INTEGER NOT NULL,
                    alerts TEXT NOT NULL
                )
                """
            )

    def save_reading(self, reading: WeatherReading) -> None:
        with self._connect() as connection:
            connection.execute(
                """
                INSERT INTO readings (
                    timestamp,
                    device_id,
                    temperature_c,
                    humidity_percent,
                    pressure_hpa,
                    wind_speed_kmph,
                    rainfall_mm,
                    light_lux,
                    air_quality_index,
                    alerts
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    reading.timestamp,
                    reading.device_id,
                    reading.temperature_c,
                    reading.humidity_percent,
                    reading.pressure_hpa,
                    reading.wind_speed_kmph,
                    reading.rainfall_mm,
                    reading.light_lux,
                    reading.air_quality_index,
                    json.dumps(reading.alerts),
                ),
            )
        self.sync_cloud()

    def fetch_readings(self, limit: int = 100) -> list[dict[str, Any]]:
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT *
                FROM readings
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

        readings: list[dict[str, Any]] = []
        for row in reversed(rows):
            item = dict(row)
            item["alerts"] = json.loads(item["alerts"])
            readings.append(item)
        return readings

    def count_readings(self) -> int:
        with self._connect() as connection:
            row = connection.execute("SELECT COUNT(*) AS total FROM readings").fetchone()
        return int(row["total"])

    def clear(self) -> None:
        with self._connect() as connection:
            connection.execute("DELETE FROM readings")
            connection.execute("DELETE FROM sqlite_sequence WHERE name = ?", ("readings",))
        self.sync_cloud()

    def sync_cloud(self) -> None:
        readings = self.fetch_readings(limit=500)
        latest = readings[-1] if readings else None
        payload = {
            "cloud_provider": "Simulated Firebase/ThingSpeak Cloud",
            "device_id": latest["device_id"] if latest else "SIM-WEATHER-001",
            "last_sync_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "total_records": self.count_readings(),
            "latest_reading": latest,
            "readings": readings,
        }
        self.cloud_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def cloud_status(self) -> dict[str, Any]:
        if not self.cloud_path.exists():
            return {"exists": False, "path": str(self.cloud_path), "total_records": 0, "last_sync_utc": None}

        payload = json.loads(self.cloud_path.read_text(encoding="utf-8"))
        return {
            "exists": True,
            "path": str(self.cloud_path),
            "total_records": payload.get("total_records", 0),
            "last_sync_utc": payload.get("last_sync_utc"),
        }
