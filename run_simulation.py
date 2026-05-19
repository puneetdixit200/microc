from __future__ import annotations

import argparse
import time

from weather_monitoring.simulator import WeatherSimulator
from weather_monitoring.storage import WeatherStorage


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate simulated IoT weather readings.")
    parser.add_argument("--samples", type=int, default=25, help="Number of readings to generate.")
    parser.add_argument("--interval", type=float, default=0.2, help="Delay in seconds between readings.")
    parser.add_argument("--seed", type=int, default=None, help="Optional random seed for repeatable data.")
    parser.add_argument("--clear", action="store_true", help="Clear existing readings before generating data.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    simulator = WeatherSimulator(seed=args.seed)
    storage = WeatherStorage()

    if args.clear:
        storage.clear()

    for index in range(args.samples):
        reading = simulator.next_reading()
        storage.save_reading(reading)
        alert_text = ", ".join(reading.alerts) if reading.alerts else "Normal"
        print(
            f"{index + 1:03d} | {reading.timestamp} | "
            f"{reading.temperature_c:.2f} C | {reading.humidity_percent:.2f}% | "
            f"{reading.pressure_hpa:.2f} hPa | {alert_text}"
        )
        if args.interval > 0:
            time.sleep(args.interval)

    print(f"\nSQLite database: {storage.db_path}")
    print(f"Simulated cloud JSON: {storage.cloud_path}")


if __name__ == "__main__":
    main()

