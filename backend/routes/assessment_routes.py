from datetime import date

from flask import Blueprint, jsonify, request

from data_access.district_lookup import get_district_coordinates
from services.weather_service import (
    get_current_weather,
    get_7_day_forecast
)
from services.advisory_service import analyze_weather_risks
from services.crop_service import check_crop_stage_consistency
from services.irrigation_service import generate_irrigation_guidance
from services.weekly_outlook_service import generate_weekly_outlook


assessment_bp = Blueprint("assessment", __name__)


@assessment_bp.route("/api/assess", methods=["POST"])
def assess_farm():
    data = request.get_json(silent=True) or {}

    district = data.get("district")
    crop_stage = data.get("crop_stage")
    sowing_date = data.get("sowing_date")

    # -------------------------------------------------
    # VALIDATE REQUIRED FARM CONTEXT
    # -------------------------------------------------

    if not district or not crop_stage:
        return jsonify({
            "success": False,
            "message": "district and crop_stage are required"
        }), 400

    # -------------------------------------------------
    # CALCULATE CROP AGE
    # -------------------------------------------------

    crop_age_days = None

    if sowing_date:
        try:
            sowing_date_obj = date.fromisoformat(sowing_date)

            if sowing_date_obj > date.today():
                return jsonify({
                    "success": False,
                    "message": "sowing_date cannot be in the future"
                }), 400

            crop_age_days = (
                date.today() - sowing_date_obj
            ).days

        except ValueError:
            return jsonify({
                "success": False,
                "message": (
                    "sowing_date must be in YYYY-MM-DD format"
                )
            }), 400

    # -------------------------------------------------
    # CHECK CROP-STAGE CONSISTENCY
    # -------------------------------------------------

    crop_stage_check = check_crop_stage_consistency(
        crop_stage,
        crop_age_days
    )

    # -------------------------------------------------
    # FIND DISTRICT COORDINATES
    # -------------------------------------------------

    coordinates = get_district_coordinates(district)

    if not coordinates:
        return jsonify({
            "success": False,
            "message": f"District '{district}' was not found"
        }), 404

    # -------------------------------------------------
    # GET LIVE WEATHER
    # -------------------------------------------------

    current_weather = get_current_weather(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    # -------------------------------------------------
    # GET 7-DAY FORECAST
    # -------------------------------------------------

    forecast = get_7_day_forecast(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    # -------------------------------------------------
    # RUN RISK AND ADVISORY ANALYSIS
    # -------------------------------------------------

    if crop_stage_check.get("consistent") is False:
        assessment = {
            "available": False,
            "overall_status": "context_check_required",
            "crop": "Rice",
            "crop_stage": crop_stage,
            "risks": [],
            "message": (
                "Please verify the sowing date and crop stage before "
                "using stage-specific farm advisories."
            )
        }
    else:
        assessment = analyze_weather_risks(
            current_weather,
            forecast,
            crop_stage
        )

    # -------------------------------------------------
    # GENERATE IRRIGATION GUIDANCE
    # -------------------------------------------------

    irrigation_guidance = generate_irrigation_guidance(
        current_weather,
        forecast,
        crop_stage
    )

    # -------------------------------------------------
    # GENERATE WEEKLY OUTLOOK
    # -------------------------------------------------

    weekly_outlook = generate_weekly_outlook(
        forecast
    )

    # -------------------------------------------------
    # UNIFIED AGRISENSE FARM ASSESSMENT
    # -------------------------------------------------

    return jsonify({
        "success": True,

        "farm_context": {
            "district": district,
            "crop": "Rice",
            "crop_stage": crop_stage,
            "sowing_date": sowing_date,
            "crop_age_days": crop_age_days
        },

        "location": {
            "latitude": coordinates["latitude"],
            "longitude": coordinates["longitude"]
        },

        "current_weather": current_weather,

        "forecast": forecast,

        "crop_stage_check": crop_stage_check,

        "irrigation_guidance": irrigation_guidance,

        "weekly_outlook": weekly_outlook,

        "assessment": assessment
    })