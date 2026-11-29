"""Flask application factory and API routes for AirCare AI."""

from __future__ import annotations

import os
from typing import Any

from flask import Flask, jsonify, render_template, request
from flask_cors import CORS

from config import get_settings
from services.air_quality import (
    POPULAR_CITIES,
    AirQualityError,
    fetch_air_quality,
    get_demo_air_quality,
    list_demo_scenarios,
    search_cities,
)
from services.gemini_assistant import ask_gemini_assistant
from services.recommendations import build_recommendations


def create_app() -> Flask:
    """Create and configure the AirCare AI Flask application."""
    app = Flask(__name__)
    app.config["TEMPLATES_AUTO_RELOAD"] = True
    app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    @app.after_request
    def disable_stale_cache(response: Any) -> Any:
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
        return response

    @app.get("/")
    def index() -> str:
        return render_template("index.html")

    @app.get("/api/health")
    def health() -> Any:
        settings = get_settings()
        return jsonify(
            {
                "status": "ok",
                "gemini_configured": bool(settings.gemini_api_key),
                "gemini_model": settings.gemini_model,
                "popular_cities": POPULAR_CITIES,
                "demo_scenarios": list_demo_scenarios(),
            }
        )

    @app.get("/api/cities/search")
    def api_search_cities() -> Any:
        query = request.args.get("q", "")
        settings = get_settings()
        try:
            results = search_cities(query, timeout=settings.request_timeout)
        except AirQualityError as exc:
            return jsonify({"error": exc.message}), exc.status_code
        return jsonify({"results": results})

    @app.get("/api/air-quality")
    def api_air_quality() -> Any:
        raw_lat = request.args.get("lat")
        raw_lon = request.args.get("lon")
        city = request.args.get("city", "").strip()
        country = request.args.get("country", "").strip()
        admin1 = request.args.get("admin1", "").strip()

        if raw_lat is None or raw_lon is None:
            return jsonify({"error": "Latitude (lat) and longitude (lon) are required."}), 400

        try:
            lat = float(raw_lat)
            lon = float(raw_lon)
        except ValueError:
            return jsonify({"error": "Invalid coordinates provided."}), 400

        if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
            return jsonify({"error": "Coordinates are out of valid range."}), 400

        settings = get_settings()
        try:
            aqi_data = fetch_air_quality(
                latitude=lat,
                longitude=lon,
                city=city,
                country=country,
                admin1=admin1,
                timeout=settings.request_timeout,
            )
        except AirQualityError as exc:
            return jsonify({"error": exc.message}), exc.status_code

        return jsonify(
            {
                "air_quality": aqi_data,
                "recommendations": build_recommendations(aqi_data),
            }
        )

    @app.get("/api/demo")
    def api_demo() -> Any:
        scenario = request.args.get("scenario", "moderate")
        try:
            aqi_data = get_demo_air_quality(scenario)
        except AirQualityError as exc:
            return jsonify({"error": exc.message}), exc.status_code

        return jsonify(
            {
                "air_quality": aqi_data,
                "recommendations": build_recommendations(aqi_data),
            }
        )

    @app.post("/api/assistant/chat")
    def api_assistant_chat() -> Any:
        body = request.get_json(silent=True) or {}
        question = str(body.get("question", ""))
        profile = str(body.get("profile", "general"))
        aqi_context = body.get("aqi_context")
        history = body.get("history") if isinstance(body.get("history"), list) else []

        settings = get_settings()
        result = ask_gemini_assistant(
            question=question,
            profile=profile,
            aqi_context=aqi_context if isinstance(aqi_context, dict) else None,
            history=history,
            api_key=settings.gemini_api_key,
            model=settings.gemini_model,
            timeout=settings.request_timeout,
        )

        if not result.get("ok"):
            return jsonify({"error": result.get("error", "Assistant request failed.")}), int(
                result.get("status_code", 500)
            )
        return jsonify(result)

    return app


app = create_app()

if __name__ == "__main__":
    cfg = get_settings()
    port = int(os.environ.get("PORT", cfg.port))
    app.run(host="0.0.0.0", port=port, debug=cfg.debug)
