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

    alerts = detect_alerts(reading)

    assert "High Temperature" in alerts
    assert "High Humidity" in alerts
    assert "Low Pressure" in alerts
    assert "High Wind" in alerts
    assert "Poor Air Quality" in alerts

