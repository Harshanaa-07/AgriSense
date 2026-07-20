import os

from flask import Flask, jsonify
from flask_cors import CORS

from routes.weather_routes import weather_bp
from routes.advisory_routes import advisory_bp
from routes.assessment_routes import assessment_bp


app = Flask(__name__)

# Allow frontend applications to access the API.
# This can be restricted to the deployed Vercel domain later.
CORS(app)


# Register API routes
app.register_blueprint(weather_bp)
app.register_blueprint(advisory_bp)
app.register_blueprint(assessment_bp)


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "success",
        "message": "AgriSense API is running"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )