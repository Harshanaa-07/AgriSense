import requests

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


def get_current_weather(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "precipitation",
            "wind_speed_10m"
        ],
        "timezone": "Asia/Kolkata"
    }

    try:
        response = requests.get(
            OPEN_METEO_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()
        current = data.get("current", {})

        return {
            "available": True,
            "temperature_c": current.get("temperature_2m"),
            "humidity_percent": current.get("relative_humidity_2m"),
            "precipitation_mm": current.get("precipitation"),
            "wind_speed_kmh": current.get("wind_speed_10m"),
            "observed_at": current.get("time"),
            "source": "Open-Meteo",
            "data_type": "live"
        }

    except requests.RequestException as error:
        return {
            "available": False,
            "error": str(error),
            "source": "Open-Meteo",
            "data_type": "live"
        }

def get_7_day_forecast(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum",
            "precipitation_probability_max",
            "wind_speed_10m_max"
        ],
        "forecast_days": 7,
        "timezone": "Asia/Kolkata"
    }

    try:
        response = requests.get(
            OPEN_METEO_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()
        daily = data.get("daily", {})

        dates = daily.get("time", [])
        max_temps = daily.get("temperature_2m_max", [])
        min_temps = daily.get("temperature_2m_min", [])
        rainfall = daily.get("precipitation_sum", [])
        rain_probability = daily.get(
            "precipitation_probability_max", []
        )
        max_wind = daily.get("wind_speed_10m_max", [])

        forecast = []

        for i in range(len(dates)):
            forecast.append({
                "date": dates[i],
                "max_temperature_c": max_temps[i],
                "min_temperature_c": min_temps[i],
                "rainfall_mm": rainfall[i],
                "rain_probability_percent": rain_probability[i],
                "max_wind_speed_kmh": max_wind[i]
            })

        return {
            "available": True,
            "forecast": forecast,
            "source": "Open-Meteo",
            "data_type": "forecast"
        }

    except requests.RequestException as error:
        return {
            "available": False,
            "forecast": [],
            "error": str(error),
            "source": "Open-Meteo",
            "data_type": "forecast"
        }