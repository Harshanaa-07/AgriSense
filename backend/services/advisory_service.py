def analyze_weather_risks(current_weather, forecast, crop_stage):
    risks = []

    # -------------------------------------------------
    # WEATHER DATA VALIDATION
    # -------------------------------------------------

    if not current_weather.get("available"):
        return {
            "available": False,
            "risks": [],
            "message": (
                "Risk assessment unavailable because "
                "live weather data is missing."
            )
        }

    if not forecast.get("available"):
        return {
            "available": False,
            "risks": [],
            "message": (
                "Risk assessment unavailable because "
                "forecast data is missing."
            )
        }

    forecast_days = forecast.get("forecast", [])

    if not forecast_days:
        return {
            "available": False,
            "risks": [],
            "message": (
                "Risk assessment unavailable because "
                "forecast data is empty."
            )
        }

    # -------------------------------------------------
    # 1. HEAT STRESS SCREENING RULE
    # -------------------------------------------------

    # Flowering is treated as the most heat-sensitive
    # stage in this V1 screening rule.
    heat_sensitive_stages = ["Flowering"]

    hot_days = [
        day
        for day in forecast_days
        if day.get("max_temperature_c") is not None
        and day["max_temperature_c"] >= 38
    ]

    if crop_stage in heat_sensitive_stages and hot_days:
        highest_temperature = max(
            day["max_temperature_c"]
            for day in hot_days
        )

        risks.append({
            "risk_name": "Heat Stress",
            "level": "high",
            "trigger_reason": (
                f"Maximum temperature is forecast to reach "
                f"{highest_temperature} °C during the next 7 days "
                f"while the rice crop is in the {crop_stage} stage."
            ),
            "data_used": [
                "forecast.max_temperature_c",
                "crop_stage"
            ],
            "suggested_action": (
                "Maintain adequate field water where appropriate and "
                "closely monitor the crop during the "
                "high-temperature period."
            )
        })

    # -------------------------------------------------
    # 2. HEAVY RAIN / WATERLOGGING SCREENING RULE
    # -------------------------------------------------

    heavy_rain_days = [
        day
        for day in forecast_days
        if day.get("rainfall_mm") is not None
        and day["rainfall_mm"] >= 50
    ]

    if heavy_rain_days:
        highest_rainfall = max(
            day["rainfall_mm"]
            for day in heavy_rain_days
        )

        risks.append({
            "risk_name": "Heavy Rain / Waterlogging",
            "level": "high",
            "trigger_reason": (
                f"Daily rainfall is forecast to reach "
                f"{highest_rainfall} mm during the next 7 days, "
                f"which may increase waterlogging risk."
            ),
            "data_used": [
                "forecast.rainfall_mm"
            ],
            "suggested_action": (
                "Monitor field drainage and avoid unnecessary "
                "irrigation during the heavy-rain period."
            )
        })

    # -------------------------------------------------
    # 3. DRY SPELL SCREENING RULE
    # -------------------------------------------------

    consecutive_dry_days = 0
    longest_dry_spell = 0

    for day in forecast_days:
        rainfall = day.get("rainfall_mm")

        if rainfall is not None and rainfall < 1:
            consecutive_dry_days += 1

            longest_dry_spell = max(
                longest_dry_spell,
                consecutive_dry_days
            )
        else:
            consecutive_dry_days = 0

    if longest_dry_spell >= 3:
        risks.append({
            "risk_name": "Dry Spell",
            "level": "moderate",
            "trigger_reason": (
                f"The forecast indicates {longest_dry_spell} "
                f"consecutive days with less than 1 mm of "
                f"expected daily rainfall."
            ),
            "data_used": [
                "forecast.rainfall_mm"
            ],
            "suggested_action": (
                "Review field water availability and irrigation needs, "
                "and monitor soil and crop water conditions during "
                "the low-rainfall period."
            )
        })

    # -------------------------------------------------
    # OVERALL FARM STATUS
    # -------------------------------------------------

    risk_levels = [
        risk.get("level")
        for risk in risks
    ]

    if "high" in risk_levels:
        overall_status = "high_attention"

    elif "moderate" in risk_levels:
        overall_status = "attention_needed"

    else:
        overall_status = "stable"

    # -------------------------------------------------
    # FINAL ASSESSMENT
    # -------------------------------------------------

    return {
        "available": True,
        "crop": "Rice",
        "crop_stage": crop_stage,
        "overall_status": overall_status,
        "risks": risks,
        "message": (
            "Weather data is available for risk assessment."
        )
    }