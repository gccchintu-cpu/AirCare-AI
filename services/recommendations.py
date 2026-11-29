"""Rule-based health, indoor air quality, and eco-lifestyle recommendations."""

from __future__ import annotations

from typing import Any

HEALTH_GUIDANCE_BY_STATUS: dict[str, dict[str, Any]] = {
    "Good": {
        "outdoor_window": "All day",
        "mask_advice": "No mask needed for air quality.",
        "general": {
            "headline": "Great conditions for outdoor living",
            "advice": "Enjoy walks, sports, errands, and park visits freely.",
            "tips": [
                "Ideal time for outdoor exercise, gardening, and community walks.",
                "Choose tree-lined streets away from heavy traffic corridors for the cleanest air.",
                "Stay hydrated during longer outdoor sessions.",
            ],
        },
        "children": {
            "headline": "Safe for active outdoor play",
            "advice": "Recess, outdoor sports, and playground time are well suited to today's air.",
            "tips": [
                "Encourage normal outdoor play and physical education.",
                "Keep routine asthma inhalers accessible as usual if a child uses one.",
                "Schedule longer park outings while air quality remains clean.",
            ],
        },
        "older_adults": {
            "headline": "Comfortable air for daily walks",
            "advice": "Gentle to moderate outdoor walks and social outings are well supported.",
            "tips": [
                "Great day for morning or afternoon strolls.",
                "Pace vigorous exercise comfortably and take shade breaks if sunny.",
                "Keep windows cracked open to refresh indoor living spaces.",
            ],
        },
    },
    "Moderate": {
        "outdoor_window": "Early morning or evening",
        "mask_advice": "Optional for unusually sensitive individuals near busy roads.",
        "general": {
            "headline": "Generally safe with light awareness",
            "advice": "Most people can stay active outdoors; watch for mild irritation during intense exertion.",
            "tips": [
                "Prefer parks and side streets over high-traffic avenues.",
                "If jogging or cycling, schedule sessions outside peak rush hours.",
                "Take short rest breaks if you notice dry throat or eye irritation.",
            ],
        },
        "children": {
            "headline": "Normal play with rest breaks",
            "advice": "Children can play outside normally, while unusually sensitive kids should pace vigorous running.",
            "tips": [
                "Include water and shade breaks during active sports.",
                "Avoid play areas directly adjacent to idling buses or heavy traffic.",
                "Watch for coughing or unusual fatigue during strenuous games.",
            ],
        },
        "older_adults": {
            "headline": "Prefer low-traffic outdoor routes",
            "advice": "Light outdoor walks are fine; avoid prolonged heavy exertion near traffic.",
            "tips": [
                "Walk during calmer morning hours when road emissions are lower.",
                "Shorten strenuous outdoor chores if air feels hazy.",
                "Keep indoor rooms aired out briefly when outdoor traffic subsides.",
            ],
        },
    },
    "Unhealthy for Sensitive Groups": {
        "outdoor_window": "Morning or lighter outdoor sessions",
        "mask_advice": "Well-fitted N95 / KN95 mask helpful outdoors for sensitive groups.",
        "general": {
            "headline": "Sensitive groups should reduce prolonged exertion",
            "advice": "The general public is less likely to be affected, though pacing intense outdoor workouts is wise.",
            "tips": [
                "Move strenuous outdoor runs or sports near busy roadways to quieter parks or indoors.",
                "Take more frequent breaks during prolonged outdoor work or exercise.",
                "Watch for mild throat or eye irritation if spending hours outside.",
            ],
        },
        "children": {
            "headline": "Limit prolonged vigorous outdoor play",
            "advice": "Children breathe faster per body weight; shorten intense outdoor sports and add indoor breaks.",
            "tips": [
                "Keep active playground games shorter and schedule rest/water breaks.",
                "Move intense sports practices indoors or away from heavy-traffic streets.",
                "Monitor sensitive children closely and consult a clinician if symptoms arise.",
            ],
        },
        "older_adults": {
            "headline": "Reduce prolonged or heavy outdoor exertion",
            "advice": "Stick to shorter, gentle walks during calmer traffic hours and avoid strenuous outdoor chores.",
            "tips": [
                "Postpone long outdoor errands to cleaner hours.",
                "Wear a properly fitted N95/KN95 mask if walking along busy roads.",
                "Run indoor air filtration and stay hydrated.",
            ],
        },
    },
    "Unhealthy": {
        "outdoor_window": "Short essential trips only",
        "mask_advice": "Well-fitted N95 / KN95 / FFP2 mask recommended outdoors.",
        "general": {
            "headline": "Everyone may begin to experience health effects",
            "advice": "Move intense workouts indoors and shorten prolonged outdoor stays.",
            "tips": [
                "Replace outdoor runs and cycling with indoor stretching, yoga, or gym workouts.",
                "Use a well-fitted N95/KN95 mask when commuting or walking outdoors.",
                "Rinse face and hands after returning indoors to clear settled particles.",
            ],
        },
        "children": {
            "headline": "Move active recess and sports indoors",
            "advice": "Children and teens should avoid prolonged or heavy outdoor exertion today.",
            "tips": [
                "Switch active playground games and sports practices to indoor spaces.",
                "Keep necessary outdoor walks brief and away from main roadways.",
                "Consult a healthcare professional promptly if a child develops coughing or wheezing.",
            ],
        },
        "older_adults": {
            "headline": "Avoid prolonged outdoor activity",
            "advice": "Stay indoors during peak pollution and keep windows closed with filtered indoor air.",
            "tips": [
                "Reschedule non-essential outdoor errands to a cleaner day.",
                "Wear a snug N95/KN95 mask if stepping outside is unavoidable.",
                "Use HEPA air purification indoors and stay hydrated.",
            ],
        },
    },
    "Very Unhealthy": {
        "outdoor_window": "Minimize outdoor exposure",
        "mask_advice": "Wear a well-fitted N95 / KN95 / FFP2 mask for any necessary outdoor travel.",
        "general": {
            "headline": "Health alert — avoid outdoor workouts",
            "advice": "Risk of health effects is increased for everyone; keep physical activity indoors.",
            "tips": [
                "Cancel outdoor sports, jogging, and long walks today.",
                "Keep car cabin air set to recirculate mode while driving.",
                "Wear a snug N95/KN95 mask with a proper nose-bridge seal outdoors.",
            ],
        },
        "children": {
            "headline": "Keep children indoors",
            "advice": "Suspend outdoor recess and sports; prioritize clean filtered indoor air.",
            "tips": [
                "Organize calm indoor games, reading, and creative activities.",
                "Ensure school or home rooms stay sealed against smoky or hazy outdoor air.",
                "Seek prompt medical advice if any child experiences breathing discomfort.",
            ],
        },
        "older_adults": {
            "headline": "Remain indoors with clean air",
            "advice": "Avoid all outdoor exertion and run HEPA air purification if available.",
            "tips": [
                "Have groceries or essentials delivered when possible.",
                "Keep bedroom and living-room windows sealed.",
                "Follow existing care plans and contact a healthcare provider if feeling unwell.",
            ],
        },
    },
    "Hazardous": {
        "outdoor_window": "Stay indoors",
        "mask_advice": "N95 / KN95 / FFP2 respirator essential even for brief outdoor exposure.",
        "general": {
            "headline": "Emergency air alert — stay indoors",
            "advice": "Everyone is more likely to be affected. Avoid all outdoor activity, seal indoor spaces, and filter air.",
            "tips": [
                "Stay indoors as much as possible and postpone all outdoor errands.",
                "Use a properly sealed N95/KN95 respirator if you must step outside.",
                "Avoid adding indoor smoke from cooking fumes, candles, or incense.",
            ],
        },
        "children": {
            "headline": "Strict indoor protection for kids",
            "advice": "Keep infants and children indoors in the cleanest, filtered room available.",
            "tips": [
                "Keep all outdoor school and neighborhood play indoors.",
                "Seal window gaps with draft stoppers or damp towels if haze enters.",
                "Contact a doctor promptly if coughing or shortness of breath develops.",
            ],
        },
        "older_adults": {
            "headline": "Stay inside and monitor comfort",
            "advice": "Avoid going outdoors; create a clean-air room with closed windows and HEPA filtration.",
            "tips": [
                "Rest indoors and avoid heavy indoor chores that stir up dust.",
                "Keep prescribed medications nearby and check in with family members.",
                "Consult a healthcare professional immediately for any respiratory or chest symptoms.",
            ],
        },
    },
}


def build_recommendations(aqi_data: dict[str, Any]) -> dict[str, Any]:
    """Generate health, indoor air, and eco-friendly recommendations for an AQI payload."""
    aqi_info = aqi_data["aqi"]
    status = aqi_info["status"]
    aqi_val = aqi_info["value"]
    dominant = aqi_info.get("dominant_pollutant", "PM2.5")

    health_block = HEALTH_GUIDANCE_BY_STATUS.get(status, HEALTH_GUIDANCE_BY_STATUS["Moderate"])

    # Indoor ventilation advice tied to current outdoor AQI
    if aqi_val <= 50:
        ventilation = {
            "mode": "Open Windows Freely",
            "badge": "Recommended",
            "tone": "good",
            "reason": f"Outdoor AQI is {aqi_val} ({status}). Cross-ventilating now helps flush out indoor CO₂ and household VOCs.",
        }
    elif aqi_val <= 100:
        ventilation = {
            "mode": "Brief Timed Ventilation",
            "badge": "15–20 min windows",
            "tone": "moderate",
            "reason": f"Outdoor AQI is {aqi_val} ({status}). Air out rooms briefly during calmer low-traffic hours rather than leaving windows open all day.",
        }
    else:
        ventilation = {
            "mode": "Keep Windows Closed & Filter",
            "badge": "Seal & Purify",
            "tone": "alert",
            "reason": f"Outdoor AQI is {aqi_val} ({status}, driven by {dominant}). Keep windows shut and run a HEPA purifier or clean AC filter.",
        }

    indoor_pillars = [
        {
            "category": "Ventilation Strategy",
            "icon": "wind",
            "summary": ventilation["reason"],
            "actions": [
                "Use kitchen exhaust hoods vented outdoors whenever frying or boiling.",
                "Check the 24-hour AQI chart to open windows only during the cleanest dip.",
                "Keep bathroom exhaust fans running 15 minutes after showers to prevent mold.",
            ],
        },
        {
            "category": "Dust & Particle Control",
            "icon": "sparkles",
            "summary": "Fine particles settle onto floors and fabrics and get kicked back into breathing zones.",
            "actions": [
                "Wipe surfaces with a damp microfiber cloth instead of dry dusting or sweeping.",
                "Vacuum weekly using a vacuum fitted with a true HEPA filter.",
                "Leave outdoor shoes at the entrance and wash bedding weekly in warm water.",
            ],
        },
        {
            "category": "Indoor Pollution Sources",
            "icon": "shield",
            "summary": "Indoor air can become 2–5× more polluted than outdoor air during cooking or burning.",
            "actions": [
                "Avoid burning candles, incense, wood, or tobacco indoors—especially when AQI is elevated.",
                "Choose fragrance-free, low-VOC cleaning sprays and water-based paints.",
                "Keep indoor relative humidity between 40% and 55% to discourage dust mites and mold.",
            ],
        },
    ]

    # Eco-friendly commute recommendation adapts safely to current AQI
    if aqi_val <= 100:
        commute_spotlight = {
            "headline": "Active & Shared Mobility Day",
            "detail": (
                f"With AQI at {aqi_val} ({status}), cycling, walking along greener side streets, "
                "or taking public transit are great ways to cut local tailpipe emissions."
            ),
        }
    else:
        commute_spotlight = {
            "headline": "Clean Transit Over Heavy Outdoor Cycling",
            "detail": (
                f"Because AQI is {aqi_val} ({status}), prioritize enclosed public transit (metro/electric bus) "
                "or carpooling with recirculated cabin air instead of strenuous outdoor cycling."
            ),
        }

    eco_habits = [
        {
            "title": "Public Transport",
            "impact": "Up to 45–75% lower per-person CO₂ & NO₂ vs solo driving",
            "description": "Replacing even two solo car trips per week with metro, tram, or bus reduces urban nitrogen oxides and fine particulate traffic dust.",
        },
        {
            "title": "Smart Cycling & Walking",
            "impact": "Zero tailpipe emissions on short <5 km trips",
            "description": "Short errands under 3–5 km cause the highest cold-engine emissions when driven. Walk or cycle on clean-air days using low-traffic greenways.",
        },
        {
            "title": "Carpooling & Trip Chaining",
            "impact": "Cuts vehicle-kilometers & tire/brake PM10 dust",
            "description": "Share school runs or office commutes with neighbors and combine errands into one loop so engines stay warm and fewer cars idle.",
        },
        {
            "title": "Low-Emission Daily Habits",
            "impact": "Reduces neighborhood smoke & peak power demand",
            "description": "Turn off engines instead of idling, avoid burning garden waste, line-dry laundry when clean, and shift heavy appliances off peak grid hours.",
        },
    ]

    return {
        "health": {
            "status": status,
            "dominant_pollutant": dominant,
            "outdoor_window": health_block["outdoor_window"],
            "mask_advice": health_block["mask_advice"],
            "audiences": {
                "general": health_block["general"],
                "children": health_block["children"],
                "older_adults": health_block["older_adults"],
            },
            "disclaimer": (
                "Informational air-quality guidance only — not a medical diagnosis or treatment plan. "
                "Consult a qualified healthcare professional if you or a family member experience breathing or cardiovascular symptoms."
            ),
        },
        "indoor": {
            "ventilation": ventilation,
            "pillars": indoor_pillars,
        },
        "eco": {
            "spotlight": commute_spotlight,
            "habits": eco_habits,
        },
    }
