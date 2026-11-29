"""Open-Meteo air quality client, AQI categorization, and labeled demo scenarios."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

POPULAR_CITIES: list[dict[str, Any]] = [
    {"name": "London", "country": "United Kingdom", "admin1": "England", "latitude": 51.5085, "longitude": -0.1257},
    {"name": "New York", "country": "United States", "admin1": "New York", "latitude": 40.7143, "longitude": -74.006},
    {"name": "Tokyo", "country": "Japan", "admin1": "Tokyo", "latitude": 35.6895, "longitude": 139.6917},
    {"name": "New Delhi", "country": "India", "admin1": "Delhi", "latitude": 28.6139, "longitude": 77.209},
    {"name": "Singapore", "country": "Singapore", "admin1": "Central Singapore", "latitude": 1.2897, "longitude": 103.8501},
    {"name": "Sydney", "country": "Australia", "admin1": "New South Wales", "latitude": -33.8678, "longitude": 151.2073},
]

POLLUTANT_META: list[dict[str, Any]] = [
    {
        "key": "pm2_5",
        "name": "Fine Particulate Matter",
        "formula": "PM2.5",
        "unit": "µg/m³",
        "who_guideline": 15.0,
        "max_scale": 150.0,
        "description": "Tiny inhalable particles (≤2.5 µm) from traffic, smoke, and industry that reach deep into lungs.",
    },
    {
        "key": "pm10",
        "name": "Coarse Particulate Matter",
        "formula": "PM10",
        "unit": "µg/m³",
        "who_guideline": 45.0,
        "max_scale": 250.0,
        "description": "Coarser dust, pollen, and road particles (≤10 µm) that can irritate eyes, nose, and airways.",
    },
    {
        "key": "nitrogen_dioxide",
        "name": "Nitrogen Dioxide",
        "formula": "NO₂",
        "unit": "µg/m³",
        "who_guideline": 25.0,
        "max_scale": 200.0,
        "description": "Traffic and fuel-combustion gas commonly elevated near busy roads and intersections.",
    },
    {
        "key": "ozone",
        "name": "Ground-Level Ozone",
        "formula": "O₃",
        "unit": "µg/m³",
        "who_guideline": 100.0,
        "max_scale": 240.0,
        "description": "Formed when sunlight reacts with vehicle and industrial emissions; often peaks in the afternoon.",
    },
    {
        "key": "sulphur_dioxide",
        "name": "Sulfur Dioxide",
        "formula": "SO₂",
        "unit": "µg/m³",
        "who_guideline": 40.0,
        "max_scale": 150.0,
        "description": "Gas released from fossil-fuel power generation and shipping that can irritate airways.",
    },
    {
        "key": "carbon_monoxide",
        "name": "Carbon Monoxide",
        "formula": "CO",
        "unit": "µg/m³",
        "who_guideline": 4000.0,
        "max_scale": 10000.0,
        "description": "Colorless gas from incomplete combustion in engines, generators, and indoor heaters.",
    },
    {
        "key": "dust",
        "name": "Saharan / Mineral Dust",
        "formula": "Dust",
        "unit": "µg/m³",
        "who_guideline": 50.0,
        "max_scale": 300.0,
        "description": "Wind-blown mineral particles carried across regions that increase haze and coarse particulate load.",
    },
]

AQI_BANDS: list[dict[str, Any]] = [
    {
        "max": 50,
        "status": "Good",
        "level": 1,
        "color": "#10b981",
        "badge_bg": "rgba(16, 185, 129, 0.16)",
        "summary": "Air quality is satisfactory, and air pollution poses little or no risk.",
    },
    {
        "max": 100,
        "status": "Moderate",
        "level": 2,
        "color": "#f59e0b",
        "badge_bg": "rgba(245, 158, 11, 0.16)",
        "summary": "Air quality is acceptable; however, unusually sensitive people may experience minor irritation.",
    },
    {
        "max": 150,
        "status": "Unhealthy for Sensitive Groups",
        "level": 3,
        "color": "#f97316",
        "badge_bg": "rgba(249, 115, 22, 0.18)",
        "summary": "Children, older adults, and sensitive groups may experience health effects; the general public is less likely to be affected.",
    },
    {
        "max": 200,
        "status": "Unhealthy",
        "level": 4,
        "color": "#ef4444",
        "badge_bg": "rgba(239, 68, 68, 0.18)",
        "summary": "Some members of the general public may experience health effects; sensitive groups may experience more serious effects.",
    },
    {
        "max": 300,
        "status": "Very Unhealthy",
        "level": 5,
        "color": "#a855f7",
        "badge_bg": "rgba(168, 85, 247, 0.2)",
        "summary": "Health alert: the risk of health effects is increased for everyone. Move activities indoors and filter indoor air.",
    },
    {
        "max": 500,
        "status": "Hazardous",
        "level": 6,
        "color": "#e11d48",
        "badge_bg": "rgba(225, 29, 72, 0.22)",
        "summary": "Health warning of emergency conditions: everyone is more likely to be affected. Stay indoors with filtered air.",
    },
]

EU_AQI_BANDS: list[dict[str, Any]] = [
    {"max": 20, "status": "Good", "level": 1, "color": "#2dd4bf"},
    {"max": 40, "status": "Fair", "level": 2, "color": "#34d399"},
    {"max": 60, "status": "Moderate", "level": 3, "color": "#f59e0b"},
    {"max": 80, "status": "Poor", "level": 4, "color": "#f97316"},
    {"max": 100, "status": "Very Poor", "level": 5, "color": "#ef4444"},
    {"max": 1000, "status": "Extremely Poor", "level": 6, "color": "#a855f7"},
]

DEMO_SCENARIOS: dict[str, dict[str, Any]] = {
    "good": {
        "id": "good",
        "label": "Clean Coastal Morning",
        "city": "Portland (Demo)",
        "admin1": "Oregon",
        "country": "United States",
        "latitude": 45.5152,
        "longitude": -122.6784,
        "us_aqi": 28,
        "european_aqi": 24,
        "pm2_5": 5.2,
        "pm10": 11.4,
        "nitrogen_dioxide": 12.0,
        "ozone": 44.0,
        "sulphur_dioxide": 1.8,
        "carbon_monoxide": 175.0,
        "dust": 1.2,
        "uv_index": 3.4,
    },
    "moderate": {
        "id": "moderate",
        "label": "Urban Rush Hour",
        "city": "London (Demo)",
        "admin1": "England",
        "country": "United Kingdom",
        "latitude": 51.5085,
        "longitude": -0.1257,
        "us_aqi": 82,
        "european_aqi": 52,
        "pm2_5": 26.8,
        "pm10": 42.5,
        "nitrogen_dioxide": 48.0,
        "ozone": 62.0,
        "sulphur_dioxide": 6.4,
        "carbon_monoxide": 410.0,
        "dust": 6.5,
        "uv_index": 2.9,
    },
    "sensitive": {
        "id": "sensitive",
        "label": "Busy Corridor Haze",
        "city": "Los Angeles (Demo)",
        "admin1": "California",
        "country": "United States",
        "latitude": 34.0522,
        "longitude": -118.2437,
        "us_aqi": 128,
        "european_aqi": 68,
        "pm2_5": 46.5,
        "pm10": 78.0,
        "nitrogen_dioxide": 64.0,
        "ozone": 112.0,
        "sulphur_dioxide": 9.8,
        "carbon_monoxide": 690.0,
        "dust": 19.0,
        "uv_index": 5.4,
    },
    "unhealthy": {
        "id": "unhealthy",
        "label": "Winter Smog Episode",
        "city": "New Delhi (Demo)",
        "admin1": "Delhi",
        "country": "India",
        "latitude": 28.6139,
        "longitude": 77.209,
        "us_aqi": 176,
        "european_aqi": 86,
        "pm2_5": 98.4,
        "pm10": 156.0,
        "nitrogen_dioxide": 76.5,
        "ozone": 88.0,
        "sulphur_dioxide": 18.2,
        "carbon_monoxide": 1020.0,
        "dust": 41.0,
        "uv_index": 4.1,
    },
    "very_unhealthy": {
        "id": "very_unhealthy",
        "label": "Valley Thermal Inversion",
        "city": "Metro Basin (Demo)",
        "admin1": "Sample Region",
        "country": "Demo Network",
        "latitude": 37.5665,
        "longitude": 126.978,
        "us_aqi": 242,
        "european_aqi": 98,
        "pm2_5": 154.0,
        "pm10": 218.0,
        "nitrogen_dioxide": 96.0,
        "ozone": 94.0,
        "sulphur_dioxide": 27.5,
        "carbon_monoxide": 1460.0,
        "dust": 64.0,
        "uv_index": 2.2,
    },
    "hazardous": {
        "id": "hazardous",
        "label": "Hazardous Smoke & Dust Alert",
        "city": "Desert Fringe (Demo)",
        "admin1": "Sample Region",
        "country": "Demo Network",
        "latitude": 24.7136,
        "longitude": 46.6753,
        "us_aqi": 345,
        "european_aqi": 128,
        "pm2_5": 265.0,
        "pm10": 410.0,
        "nitrogen_dioxide": 88.0,
        "ozone": 122.0,
        "sulphur_dioxide": 36.0,
        "carbon_monoxide": 1890.0,
        "dust": 260.0,
        "uv_index": 6.8,
    },
}


@dataclass
class AirQualityError(Exception):
    """Domain error raised when upstream geocoding or AQI retrieval fails."""

    message: str
    status_code: int = 502


def classify_aqi(aqi_value: float | int) -> dict[str, Any]:
    """Map numeric US EPA AQI (0–500) into the six official US EPA categories."""
    numeric = max(0, round(float(aqi_value)))
    for band in AQI_BANDS:
        if numeric <= band["max"]:
            return {
                "value": numeric,
                "status": band["status"],
                "level": band["level"],
                "color": band["color"],
                "badge_bg": band["badge_bg"],
                "summary": band["summary"],
                "scale": "US EPA AQI (0–500)",
            }
    last = AQI_BANDS[-1]
    return {
        "value": numeric,
        "status": last["status"],
        "level": last["level"],
        "color": last["color"],
        "badge_bg": last["badge_bg"],
        "summary": last["summary"],
        "scale": "US EPA AQI (0–500)",
    }


def classify_european_aqi(eu_value: float | int | None) -> dict[str, Any] | None:
    """Classify European AQI strictly on its separate EEA scale (never mixed with US AQI)."""
    if eu_value is None:
        return None
    numeric = max(0, round(float(eu_value)))
    for band in EU_AQI_BANDS:
        if numeric <= band["max"]:
            return {
                "value": numeric,
                "status": band["status"],
                "level": band["level"],
                "color": band["color"],
                "scale": "European AQI (EEA)",
            }
    last = EU_AQI_BANDS[-1]
    return {
        "value": numeric,
        "status": last["status"],
        "level": last["level"],
        "color": last["color"],
        "scale": "European AQI (EEA)",
    }


def pm25_to_us_aqi(pm25: float) -> int:
    """Estimate US AQI from PM2.5 (µg/m³) using EPA breakpoints when us_aqi is missing."""
    breakpoints = [
        (0.0, 9.0, 0, 50),
        (9.1, 35.4, 51, 100),
        (35.5, 55.4, 101, 150),
        (55.5, 125.4, 151, 200),
        (125.5, 225.4, 201, 300),
        (225.5, 500.0, 301, 500),
    ]
    c = max(0.0, min(500.0, round(pm25, 1)))
    for c_low, c_high, i_low, i_high in breakpoints:
        if c <= c_high:
            return round(((i_high - i_low) / (c_high - c_low)) * (c - c_low) + i_low)
    return 500


def _build_pollutants(current: dict[str, Any]) -> list[dict[str, Any]]:
    """Build normalized pollutant card payloads from raw measurement fields."""
    pollutants: list[dict[str, Any]] = []
    for meta in POLLUTANT_META:
        raw_val = current.get(meta["key"])
        if raw_val is None:
            continue
        val = round(float(raw_val), 1)
        guideline = meta["who_guideline"]
        ratio = val / guideline if guideline else 0.0
        if ratio <= 0.75:
            severity = "low"
        elif ratio <= 1.5:
            severity = "elevated"
        else:
            severity = "high"

        percent = min(100, round((val / meta["max_scale"]) * 100))
        pollutants.append(
            {
                "key": meta["key"],
                "name": meta["name"],
                "formula": meta["formula"],
                "value": val,
                "unit": meta["unit"],
                "who_guideline": guideline,
                "severity": severity,
                "percent": percent,
                "description": meta["description"],
            }
        )
    return pollutants


def _dominant_pollutant(pollutants: list[dict[str, Any]]) -> str:
    """Identify which measured pollutant is highest relative to its WHO reference."""
    if not pollutants:
        return "PM2.5"
    worst = max(
        pollutants,
        key=lambda p: (p["value"] / p["who_guideline"]) if p["who_guideline"] else 0.0,
    )
    return str(worst["formula"])


def _build_payload(
    *,
    city: str,
    country: str,
    admin1: str,
    latitude: float,
    longitude: float,
    timezone_name: str,
    observed_at: str,
    current: dict[str, Any],
    hourly: list[dict[str, Any]],
    is_demo: bool,
    demo_label: str = "",
) -> dict[str, Any]:
    """Assemble the unified AirCare AI air quality response object."""
    us_aqi = current.get("us_aqi")
    if us_aqi is None:
        raise AirQualityError("Live US AQI reading is currently unavailable from the station.", status_code=502)

    aqi_info = classify_aqi(us_aqi)
    eu_aqi_info = classify_european_aqi(current.get("european_aqi"))
    pollutants = _build_pollutants(current)
    dominant = _dominant_pollutant(pollutants)

    return {
        "is_demo": is_demo,
        "data_source": f"Sample Demo Data ({demo_label})" if is_demo else "Open-Meteo Air Quality API (Live)",
        "location": {
            "city": city,
            "admin1": admin1,
            "country": country,
            "latitude": round(float(latitude), 4),
            "longitude": round(float(longitude), 4),
            "timezone": timezone_name,
        },
        "observed_at": observed_at,
        "aqi": {
            **aqi_info,
            "source": "Sample Demo US AQI" if is_demo else "Open-Meteo live us_aqi",
            "dominant_pollutant": dominant,
            "uv_index": round(float(current["uv_index"]), 1) if current.get("uv_index") is not None else None,
        },
        "european_aqi": eu_aqi_info,
        "pollutants": pollutants,
        "hourly": hourly,
    }


def search_cities(query: str, *, count: int = 6, timeout: float = 10.0) -> list[dict[str, Any]]:
    """Search global cities via Open-Meteo Geocoding API."""
    cleaned = query.strip()
    if len(cleaned) < 2:
        raise AirQualityError("Please enter at least 2 characters to search for a city.", status_code=400)

    try:
        response = httpx.get(
            GEOCODING_URL,
            params={"name": cleaned, "count": min(max(count, 1), 10), "language": "en", "format": "json"},
            timeout=timeout,
        )
        response.raise_for_status()
        data = response.json()
    except httpx.TimeoutException as exc:
        raise AirQualityError("City search timed out. Please check your connection and try again.", status_code=504) from exc
    except httpx.HTTPError as exc:
        raise AirQualityError("Unable to reach the geocoding service right now.", status_code=502) from exc

    results = data.get("results") or []
    return [
        {
            "id": item.get("id"),
            "name": item.get("name", ""),
            "admin1": item.get("admin1", ""),
            "country": item.get("country", ""),
            "country_code": item.get("country_code", ""),
            "latitude": item.get("latitude"),
            "longitude": item.get("longitude"),
            "timezone": item.get("timezone", "auto"),
            "population": item.get("population"),
        }
        for item in results
        if item.get("latitude") is not None and item.get("longitude") is not None
    ]


def fetch_air_quality(
    *,
    latitude: float,
    longitude: float,
    city: str,
    country: str = "",
    admin1: str = "",
    timeout: float = 12.0,
) -> dict[str, Any]:
    """Fetch real-time air quality and 24-hour forecast from Open-Meteo."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": ",".join(
            [
                "us_aqi",
                "european_aqi",
                "pm10",
                "pm2_5",
                "carbon_monoxide",
                "nitrogen_dioxide",
                "sulphur_dioxide",
                "ozone",
                "dust",
                "uv_index",
            ]
        ),
        "hourly": "us_aqi,pm2_5,pm10",
        "timezone": "auto",
        "forecast_days": 1,
    }

    try:
        response = httpx.get(AIR_QUALITY_URL, params=params, timeout=timeout)
        response.raise_for_status()
        data = response.json()
    except httpx.TimeoutException as exc:
        raise AirQualityError("Air quality service timed out. Please retry in a moment.", status_code=504) from exc
    except httpx.HTTPError as exc:
        raise AirQualityError("Unable to fetch live air quality data from Open-Meteo.", status_code=502) from exc

    current = data.get("current") or {}
    if not current:
        raise AirQualityError("No current air quality observations are available for this location.", status_code=404)

    hourly_raw = data.get("hourly") or {}
    times = hourly_raw.get("time") or []
    hourly_aqi = hourly_raw.get("us_aqi") or []
    hourly_pm25 = hourly_raw.get("pm2_5") or []
    hourly_pm10 = hourly_raw.get("pm10") or []

    hourly: list[dict[str, Any]] = []
    for idx, ts in enumerate(times[:24]):
        label = ts.split("T")[-1] if "T" in ts else ts
        aqi_val = hourly_aqi[idx] if idx < len(hourly_aqi) else None
        pm25_val = hourly_pm25[idx] if idx < len(hourly_pm25) else None
        pm10_val = hourly_pm10[idx] if idx < len(hourly_pm10) else None
        hourly.append(
            {
                "time": ts,
                "label": label,
                "us_aqi": round(float(aqi_val)) if aqi_val is not None else None,
                "pm2_5": round(float(pm25_val), 1) if pm25_val is not None else None,
                "pm10": round(float(pm10_val), 1) if pm10_val is not None else None,
            }
        )

    return _build_payload(
        city=city or f"{latitude:.2f}, {longitude:.2f}",
        country=country,
        admin1=admin1,
        latitude=latitude,
        longitude=longitude,
        timezone_name=data.get("timezone", "UTC"),
        observed_at=current.get("time", ""),
        current=current,
        hourly=hourly,
        is_demo=False,
    )


def get_demo_air_quality(scenario_id: str = "moderate") -> dict[str, Any]:
    """Return a clearly labeled sample/demo dataset for testing and demonstrations."""
    key = scenario_id.strip().lower()
    if key not in DEMO_SCENARIOS:
        raise AirQualityError(f"Unknown demo scenario '{scenario_id}'.", status_code=400)

    scenario = DEMO_SCENARIOS[key]
    base_aqi = scenario["us_aqi"]
    base_pm25 = scenario["pm2_5"]
    base_pm10 = scenario["pm10"]

    # Deterministic 24-hour diurnal curve around the scenario baseline
    curve_offsets = [
        -12, -14, -15, -13, -10, -5,
        2, 10, 14, 11, 6, 1,
        -4, -6, -3, 2, 8, 15,
        16, 12, 6, 0, -5, -9,
    ]
    hourly: list[dict[str, Any]] = []
    for hour, offset in enumerate(curve_offsets):
        factor = max(0.45, 1.0 + (offset / 100.0))
        hourly.append(
            {
                "time": f"2026-01-15T{hour:02d}:00",
                "label": f"{hour:02d}:00",
                "us_aqi": max(5, round(base_aqi * factor)),
                "pm2_5": round(max(1.0, base_pm25 * factor), 1),
                "pm10": round(max(2.0, base_pm10 * factor), 1),
            }
        )

    return _build_payload(
        city=scenario["city"],
        country=scenario["country"],
        admin1=scenario["admin1"],
        latitude=scenario["latitude"],
        longitude=scenario["longitude"],
        timezone_name="Demo Local Time",
        observed_at="Sample Scenario (Not Live)",
        current=scenario,
        hourly=hourly,
        is_demo=True,
        demo_label=scenario["label"],
    )


def list_demo_scenarios() -> list[dict[str, Any]]:
    """Return metadata for all available demo presets."""
    items: list[dict[str, Any]] = []
    for key, data in DEMO_SCENARIOS.items():
        tier = classify_aqi(data["us_aqi"])
        items.append(
            {
                "id": key,
                "label": data["label"],
                "city": data["city"],
                "us_aqi": data["us_aqi"],
                "status": tier["status"],
                "color": tier["color"],
            }
        )
    return items
