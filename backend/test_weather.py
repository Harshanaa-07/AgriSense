from data_access.district_lookup import get_district_coordinates
from services.weather_service import (
    get_current_weather,
    get_7_day_forecast
)

district = "Thanjavur"

coordinates = get_district_coordinates(district)

print("District:", district)
print("Coordinates:", coordinates)

if coordinates:
    current_weather = get_current_weather(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    print("\nCURRENT WEATHER")
    print(current_weather)

    forecast = get_7_day_forecast(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    print("\n7-DAY FORECAST")

    if forecast["available"]:
        for day in forecast["forecast"]:
            print(day)
    else:
        print("Forecast unavailable:", forecast.get("error"))

else:
    print("District not found")