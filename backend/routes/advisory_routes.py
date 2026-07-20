from flask import Blueprint, jsonify, request

from data_access.district_lookup import get_district_coordinates
from services.weather_service import (
    get_current_weather,
    get_7_day_forecast
)
from services.advisory_service import analyze_weather_risks


advisory_bp = Blueprint("advisory", __name__)


@advisory_bp.route("/api/advisory", methods=["POST"])
def get_advisory():
    data = request.get_json(silent=True) or {}

    district = data.get("district")
    crop_stage = data.get("crop_stage")

    if not district or not crop_stage:
        return jsonify({
            "success": False,
            "message": "district and crop_stage are required"
        }), 400

    coordinates = get_district_coordinates(district)

    if not coordinates:
        return jsonify({
            "success": False,
            "message": f"District '{district}' was not found"
        }), 404

    current_weather = get_current_weather(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    forecast = get_7_day_forecast(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    assessment = analyze_weather_risks(
        current_weather,
        forecast,
        crop_stage
    )

    return jsonify({
        "success": True,
        "district": district,
        "assessment": assessment
    })