from flask import Blueprint, jsonify

from data_access.district_lookup import get_district_coordinates
from services.weather_service import (
    get_current_weather,
    get_7_day_forecast
)


weather_bp = Blueprint("weather", __name__)


@weather_bp.route("/api/weather/<district>", methods=["GET"])
def get_weather(district):
    coordinates = get_district_coordinates(district)

    if not coordinates:
        return jsonify({
            "success": False,
            "message": f"District '{district}' was not found"
        }), 404

    weather = get_current_weather(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    return jsonify({
        "success": True,
        "district": district,
        "coordinates": coordinates,
        "weather": weather
    })

@weather_bp.route("/api/districts", methods=["GET"])
def get_districts():
    from data_access.district_lookup import DISTRICT_COORDINATES

    districts = sorted(DISTRICT_COORDINATES.keys())

    return jsonify({
        "success": True,
        "districts": districts
    })
@weather_bp.route("/api/forecast/<district>", methods=["GET"])
def get_forecast(district):
    coordinates = get_district_coordinates(district)

    if not coordinates:
        return jsonify({
            "success": False,
            "message": f"District '{district}' was not found"
        }), 404

    forecast = get_7_day_forecast(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    return jsonify({
        "success": True,
        "district": district,
        "coordinates": coordinates,
        "forecast": forecast
    })