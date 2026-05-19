from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import math
import random
from typing import Any


def _clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


@dataclass
class WeatherReading:
    timestamp: str
    device_id: str
    temperature_c: float
    humidity_percent: float
    pressure_hpa: float
    wind_speed_kmph: float
    rainfall_mm: float
    light_lux: int
    air_quality_index: int
    alerts: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def detect_alerts(reading: WeatherReading) -> list[str]:
    alerts: list[str] = []

    if reading.temperature_c >= 40.0:
        alerts.append("High Temperature")
    if reading.humidity_percent >= 90.0:
        alerts.append("High Humidity")
    if reading.pressure_hpa <= 990.0:
        alerts.append("Low Pressure")
    if reading.wind_speed_kmph >= 50.0:
        alerts.append("High Wind")
    if reading.rainfall_mm >= 25.0:
        alerts.append("Heavy Rainfall")
    if reading.air_quality_index >= 150:
        alerts.append("Poor Air Quality")

    return alerts


class WeatherSimulator:
    """Generates smooth simulated weather data for a virtual IoT node."""

    def __init__(self, device_id: str = "SIM-WEATHER-001", seed: int | None = None) -> None:
        self.device_id = device_id
        self._random = random.Random(seed)
        self._step = 0
        self._temperature = self._random.uniform(27.0, 32.0)
        self._humidity = self._random.uniform(55.0, 70.0)
        self._pressure = self._random.uniform(1002.0, 1015.0)
        self._wind = self._random.uniform(5.0, 18.0)
        self._rainfall = self._random.uniform(0.0, 4.0)
        self._aqi = self._random.randint(45, 95)

    def next_reading(self) -> WeatherReading:
        self._step += 1

        day_wave = math.sin(self._step / 8.0)
        humidity_wave = math.cos(self._step / 10.0)
        rain_event = self._random.random() > 0.88
        windy_event = self._random.random() > 0.92
        pollution_event = self._random.random() > 0.9

        self._temperature = _clamp(
            self._temperature + (0.35 * day_wave) + self._random.uniform(-0.8, 0.8),
            15.0,
            45.0,
        )
        self._humidity = _clamp(
            self._humidity + (0.5 * humidity_wave) + self._random.uniform(-2.0, 2.5) + (8.0 if rain_event else 0.0),
            20.0,
            95.0,
        )
        self._pressure = _clamp(
            self._pressure + self._random.uniform(-2.2, 2.0) - (10.0 if rain_event else 0.0),
            970.0,
            1045.0,
        )
        self._wind = _clamp(
            self._wind + self._random.uniform(-3.0, 4.0) + (25.0 if windy_event else 0.0),
            0.0,
            80.0,
        )
        self._rainfall = _clamp(
            (self._rainfall * 0.55) + self._random.uniform(0.0, 3.0) + (18.0 if rain_event else 0.0),
            0.0,
            50.0,
        )
        self._aqi = int(
            _clamp(
                self._aqi + self._random.randint(-8, 10) + (75 if pollution_event else 0),
                0,
                500,
            )
        )

        light_base = 65000 + int(35000 * max(0.0, day_wave))
        rain_shadow = 22000 if self._rainfall > 10 else 0
        light_lux = int(_clamp(light_base + self._random.randint(-9000, 9000) - rain_shadow, 0, 120000))

        reading = WeatherReading(
            timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"),
            device_id=self.device_id,
            temperature_c=round(self._temperature, 2),
            humidity_percent=round(self._humidity, 2),
            pressure_hpa=round(self._pressure, 2),
            wind_speed_kmph=round(self._wind, 2),
            rainfall_mm=round(self._rainfall, 2),
            light_lux=light_lux,
            air_quality_index=self._aqi,
        )
        reading.alerts = detect_alerts(reading)
        return reading

