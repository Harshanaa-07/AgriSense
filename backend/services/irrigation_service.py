def generate_irrigation_guidance(
    current_weather,
    forecast,
    crop_stage
):
    if not current_weather.get("available"):
        return {
            "available": False,
            "status": "unavailable",
            "message": (
                "Irrigation guidance is unavailable because "
                "live weather data is missing."
            )
        }

    if not forecast.get("available"):
        return {
            "available": False,
            "status": "unavailable",
            "message": (
                "Irrigation guidance is unavailable because "
                "forecast data is missing."
            )
        }

    forecast_days = forecast.get("forecast", [])

    if not forecast_days:
        return {
            "available": False,
            "status": "unavailable",
            "message": (
                "Irrigation guidance is unavailable because "
                "forecast data is empty."
            )
        }

    # Focus on the next 3 days for near-term irrigation decisions.
    next_three_days = forecast_days[:3]

    rainfall_values = [
        day.get("rainfall_mm", 0) or 0
        for day in next_three_days
    ]

    total_rainfall_3d = sum(rainfall_values)

    maximum_daily_rainfall_3d = max(
        rainfall_values,
        default=0
    )

    # -------------------------------------------------
    # 1. SIGNIFICANT RAIN EXPECTED
    # -------------------------------------------------

    if (
        total_rainfall_3d >= 20
        or maximum_daily_rainfall_3d >= 15
    ):
        return {
            "available": True,
            "status": "hold_irrigation",
            "headline": "Consider Holding Irrigation",
            "reason": (
                f"About {total_rainfall_3d:.1f} mm of rainfall "
                f"is forecast over the next 3 days."
            ),
            "suggested_action": (
                "Avoid unnecessary irrigation before expected rain. "
                "Check field water level and drainage conditions "
                "before adding more water."
            ),
            "forecast_rainfall_3d_mm": round(
                total_rainfall_3d,
                1
            )
        }

    # -------------------------------------------------
    # 2. VERY LOW RAINFALL EXPECTED
    # -------------------------------------------------

    if total_rainfall_3d < 3:
        return {
            "available": True,
            "status": "check_water_need",
            "headline": "Check Field Water Availability",
            "reason": (
                f"Only about {total_rainfall_3d:.1f} mm of rainfall "
                f"is forecast over the next 3 days."
            ),
            "suggested_action": (
                "Inspect field water level and soil moisture. "
                "Irrigation may be needed if adequate water is "
                "not available, especially during water-sensitive "
                "crop stages."
            ),
            "forecast_rainfall_3d_mm": round(
                total_rainfall_3d,
                1
            )
        }

    # -------------------------------------------------
    # 3. INTERMEDIATE CONDITIONS
    # -------------------------------------------------

    return {
        "available": True,
        "status": "monitor",
        "headline": "Monitor Before Irrigating",
        "reason": (
            f"About {total_rainfall_3d:.1f} mm of rainfall is "
            f"forecast over the next 3 days."
        ),
        "suggested_action": (
            "Check actual field water conditions before deciding "
            "whether additional irrigation is needed."
        ),
        "forecast_rainfall_3d_mm": round(
            total_rainfall_3d,
            1
        )
    }