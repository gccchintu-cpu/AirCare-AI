"""Server-side Google Gemini API integration for AirCare AI Assistant."""

from __future__ import annotations

from typing import Any

import httpx

GEMINI_ENDPOINT_TEMPLATE = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

PROFILE_LABELS: dict[str, str] = {
    "general": "General adult / household",
    "children": "Family with young children",
    "older_adults": "Older adult (65+)",
    "sensitive": "Respiratory / allergy sensitivity",
    "active": "Outdoor runner / cyclist",
}


def _format_context_summary(aqi_context: dict[str, Any] | None) -> str:
    """Summarize active city AQI and pollutants into clean text for the model prompt."""
    if not aqi_context:
        return "No city is currently loaded."

    loc = aqi_context.get("location") or {}
    aqi = aqi_context.get("aqi") or {}
    pollutants = aqi_context.get("pollutants") or []
    is_demo = bool(aqi_context.get("is_demo"))

    city_line = ", ".join(part for part in [loc.get("city"), loc.get("admin1"), loc.get("country")] if part)
    pollutant_bits = [
        f"{p.get('formula')}: {p.get('value')} {p.get('unit')}"
        for p in pollutants[:6]
        if p.get("value") is not None
    ]

    eu = aqi_context.get("european_aqi") or {}
    lines = [
        f"Data Mode: {'SAMPLE DEMO DATA (NOT LIVE)' if is_demo else 'Live Open-Meteo Observation'}",
        f"Location: {city_line or 'Unknown'}",
        f"US EPA AQI (0-500 scale): {aqi.get('value', 'N/A')} ({aqi.get('status', 'Unknown')})",
    ]
    if eu and eu.get("value") is not None:
        lines.append(f"European AQI (separate EEA scale): {eu.get('value')} ({eu.get('status', 'Unknown')})")
    lines.append(f"Dominant Pollutant: {aqi.get('dominant_pollutant', 'N/A')}")
    if pollutant_bits:
        lines.append("Measured Pollutants: " + "; ".join(pollutant_bits))
    if aqi_context.get("observed_at"):
        lines.append(f"Observation Time: {aqi_context['observed_at']}")
    return "\n".join(lines)


def _build_offline_guidance(question: str, profile: str, aqi_context: dict[str, Any] | None) -> str:
    """Provide clear, honest, non-AI data-grounded guidance when GEMINI_API_KEY is not set."""
    profile_name = PROFILE_LABELS.get(profile, PROFILE_LABELS["general"])
    if not aqi_context:
        return (
            "Gemini API is not configured yet (`GEMINI_API_KEY` is missing in `.env`). "
            "Search for a city or enable Demo Mode to inspect live AQI readings, and add your Gemini API key in `.env` "
            "to unlock conversational AI answers."
        )

    loc = aqi_context.get("location") or {}
    aqi = aqi_context.get("aqi") or {}
    city = loc.get("city", "this location")
    val = aqi.get("value", "N/A")
    status = aqi.get("status", "Unknown")
    dominant = aqi.get("dominant_pollutant", "PM2.5")
    demo_note = " *(Sample Demo Data)*" if aqi_context.get("is_demo") else ""

    pm25 = next((p for p in (aqi_context.get("pollutants") or []) if p.get("key") == "pm2_5"), None)
    pm25_text = f"PM2.5 is currently **{pm25['value']} {pm25['unit']}**." if pm25 else ""

    return (
        f"**Gemini API key not configured** — showing a local data summary for **{city}**{demo_note}:\n\n"
        f"- **Current Air Quality:** US AQI **{val} ({status})**, driven primarily by **{dominant}**. {pm25_text}\n"
        f"- **For {profile_name}:** {aqi.get('summary', 'Monitor local conditions and pace outdoor exertion accordingly.')}\n"
        f"- **Your question:** *\"{question}\"*\n\n"
        "To enable full conversational Gemini AI explanations, add `GEMINI_API_KEY=your_key_here` to your `.env` file and restart the server.\n\n"
        "*Note: AirCare AI provides informational air-quality guidance, not medical diagnoses.*"
    )


def ask_gemini_assistant(
    *,
    question: str,
    profile: str,
    aqi_context: dict[str, Any] | None,
    history: list[dict[str, str]] | None,
    api_key: str,
    model: str = "gemini-3-flash-preview",
    timeout: float = 15.0,
) -> dict[str, Any]:
    """Send a question with active AQI context to the Gemini API (server-side only)."""
    cleaned_question = question.strip()
    if not cleaned_question:
        return {
            "ok": False,
            "error": "Please enter a question about air quality.",
            "status_code": 400,
        }

    if not api_key:
        return {
            "ok": True,
            "mode": "unconfigured_fallback",
            "gemini_configured": False,
            "reply": _build_offline_guidance(cleaned_question, profile, aqi_context),
        }

    profile_label = PROFILE_LABELS.get(profile, PROFILE_LABELS["general"])
    context_summary = _format_context_summary(aqi_context)

    system_instruction = (
        "You are AirCare AI, a friendly, trustworthy personal air quality assistant helping families and communities "
        "understand urban air pollution and make safer daily choices.\n"
        "Rules:\n"
        "1. Explain AQI and pollutants (PM2.5, PM10, NO2, O3, SO2, CO, Dust) in plain, everyday language.\n"
        "2. Ground your advice strictly in the provided city air quality metrics. Keep US EPA AQI (0-500) and European AQI "
        "(EEA scale) completely separate—never mix their values or categories. If the context says SAMPLE DEMO DATA, "
        "explicitly mention that you are referencing sample demo data rather than live measurements.\n"
        "3. Tailor suggestions to the user's selected profile.\n"
        "4. NEVER provide medical diagnoses, prescribe medication, or replace a clinician. For any health symptoms, "
        "advise consulting a healthcare professional.\n"
        "5. Keep replies clear, warm, practical, and concise (around 120–220 words with short bullet points)."
    )

    contents: list[dict[str, Any]] = []
    for turn in (history or [])[-6:]:
        role = "model" if turn.get("role") == "assistant" else "user"
        text = str(turn.get("content", "")).strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})

    user_prompt = (
        f"User Profile: {profile_label}\n"
        f"Active Air Quality Context:\n{context_summary}\n\n"
        f"User Question: {cleaned_question}"
    )
    contents.append({"role": "user", "parts": [{"text": user_prompt}]})

    payload = {
        "system_instruction": {"parts": [{"text": system_instruction}]},
        "contents": contents,
        "generationConfig": {
            "temperature": 0.5,
            "maxOutputTokens": 2048,
        },
    }

    candidate_models = [model]
    if model != "gemini-3.1-flash-lite":
        candidate_models.append("gemini-3.1-flash-lite")

    response = None
    active_model = model
    for idx, candidate_model in enumerate(candidate_models):
        active_model = candidate_model
        url = GEMINI_ENDPOINT_TEMPLATE.format(model=candidate_model)
        try:
            response = httpx.post(
                url,
                headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
                json=payload,
                timeout=timeout,
            )
        except httpx.TimeoutException:
            return {
                "ok": False,
                "gemini_configured": True,
                "error": "Gemini AI took too long to respond. Please try asking again.",
                "status_code": 504,
            }
        except httpx.HTTPError:
            return {
                "ok": False,
                "gemini_configured": True,
                "error": "Network error while contacting the Gemini API.",
                "status_code": 502,
            }

        # Retry with fallback model only on model availability / temporary overload.
        if response.status_code not in (404, 503) or idx == len(candidate_models) - 1:
            break

    assert response is not None

    if response.status_code != 200:
        err_msg = ""
        try:
            err_msg = str((response.json().get("error") or {}).get("message", "")).lower()
        except Exception:
            err_msg = ""

        if response.status_code in (401, 403) or "api key not valid" in err_msg:
            msg = "Gemini API key was rejected as invalid. Please check GEMINI_API_KEY in your server .env file."
        elif response.status_code == 429:
            msg = "Gemini API rate limit reached. Please wait a moment and try again."
        else:
            msg = f"Gemini API returned status {response.status_code}. Please try again shortly."
        return {
            "ok": False,
            "gemini_configured": True,
            "error": msg,
            "status_code": 502,
        }

    data = response.json()
    candidates = data.get("candidates") or []
    parts = ((candidates[0].get("content") or {}).get("parts") or []) if candidates else []
    reply_text = "\n".join(str(p.get("text", "")) for p in parts if p.get("text")).strip()

    if not reply_text:
        return {
            "ok": False,
            "gemini_configured": True,
            "error": "Gemini returned an empty response. Please rephrase your question.",
            "status_code": 502,
        }

    return {
        "ok": True,
        "mode": "gemini",
        "gemini_configured": True,
        "model": active_model,
        "reply": reply_text,
    }
