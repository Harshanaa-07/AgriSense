from services.advisory_service import analyze_weather_risks


mock_current_weather = {
    "available": True,
    "temperature_c": 37,
    "humidity_percent": 45,
    "precipitation_mm": 0,
    "wind_speed_kmh": 15
}


mock_forecast = {
    "available": True,
    "forecast": [
        {
            "date": "2026-07-20",
            "max_temperature_c": 38.5,
            "rainfall_mm": 0.0
        },
        {
            "date": "2026-07-21",
            "max_temperature_c": 39.2,
            "rainfall_mm": 0.2
        },
        {
            "date": "2026-07-22",
            "max_temperature_c": 38.8,
            "rainfall_mm": 0.0
        },
        {
            "date": "2026-07-23",
            "max_temperature_c": 37.5,
            "rainfall_mm": 0.4
        },
        {
            "date": "2026-07-24",
            "max_temperature_c": 35,
            "rainfall_mm": 5.0
        }
    ]
}


result = analyze_weather_risks(
    mock_current_weather,
    mock_forecast,
    "Flowering"
)

print("\n--- MULTIPLE RISK TEST ---")

print("Crop Stage:", result["crop_stage"])
print("Number of Risks:", len(result["risks"]))

for risk in result["risks"]:
    print("\nRisk:", risk["risk_name"])
    print("Level:", risk["level"])
    print("Reason:", risk["trigger_reason"])