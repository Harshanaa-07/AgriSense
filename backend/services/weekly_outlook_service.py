def generate_weekly_outlook(forecast):
    if not forecast.get("available"):
        return {
            "available": False,
            "message": (
                "Weekly outlook is unavailable because "
                "forecast data is missing."
            )
        }

    forecast_days = forecast.get("forecast", [])

    if not forecast_days:
        return {
            "available": False,
            "message": (
                "Weekly outlook is unavailable because "
                "forecast data is empty."
            )
        }

    # -------------------------------------------------
    # TEMPERATURE SUMMARY
    # -------------------------------------------------

    temperature_days = [
        day
        for day in forecast_days
        if day.get("max_temperature_c") is not None
    ]

    hottest_day = max(
        temperature_days,
        key=lambda day: day["max_temperature_c"]
    )

    peak_temperature = hottest_day["max_temperature_c"]
    peak_temperature_date = hottest_day["date"]

    # -------------------------------------------------
    # RAINFALL SUMMARY
    # -------------------------------------------------

    rainfall_values = [
        day.get("rainfall_mm", 0) or 0
        for day in forecast_days
    ]

    total_rainfall = sum(rainfall_values)

    wettest_day = max(
        forecast_days,
        key=lambda day: day.get("rainfall_mm", 0) or 0
    )

    highest_daily_rainfall = (
        wettest_day.get("rainfall_mm", 0) or 0
    )

    wettest_day_date = wettest_day["date"]

    # -------------------------------------------------
    # BUILD WATCH ITEMS
    # -------------------------------------------------

    watch_items = []

    if peak_temperature >= 38:
        watch_items.append({
            "type": "heat",
            "level": "attention",
            "message": (
                f"High temperatures are expected, with a peak "
                f"of {peak_temperature} °C on "
                f"{peak_temperature_date}."
            )
        })

    if total_rainfall < 10:
        watch_items.append({
            "type": "low_rainfall",
            "level": "attention",
            "message": (
                f"Only about {total_rainfall:.1f} mm of total "
                f"rainfall is forecast over the next 7 days. "
                f"Keep watch on field water availability."
            )
        })

    if highest_daily_rainfall >= 50:
        watch_items.append({
            "type": "heavy_rain",
            "level": "high",
            "message": (
                f"Heavy rainfall may occur on "
                f"{wettest_day_date}, with about "
                f"{highest_daily_rainfall} mm forecast."
            )
        })

    if not watch_items:
        watch_items.append({
            "type": "general",
            "level": "normal",
            "message": (
                "No major weather extremes are currently "
                "identified in the 7-day forecast. Continue "
                "monitoring changing field and weather conditions."
            )
        })

    # -------------------------------------------------
    # RETURN WEEKLY OUTLOOK
    # -------------------------------------------------

    return {
        "available": True,

        "temperature_summary": {
            "peak_temperature_c": peak_temperature,
            "peak_date": peak_temperature_date
        },

        "rainfall_summary": {
            "total_7_day_mm": round(total_rainfall, 1),
            "highest_daily_rainfall_mm": highest_daily_rainfall,
            "wettest_date": wettest_day_date
        },

        "watch_items": watch_items
    }