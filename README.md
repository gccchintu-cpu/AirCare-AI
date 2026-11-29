# AirCare AI – Your Personal Air Quality Assistant

**AirCare AI** is a full-stack web application designed to help families and communities understand urban air pollution and make safer daily decisions. Built with a dark navy, green, and blue interface, it combines live global air quality data, interactive charts, Gemini AI explanations, tailored health guidance, indoor air checklists, and eco-friendly lifestyle tools.

---

## Core Features

1. **Live AQI Dashboard**
   - Displays current **US EPA AQI (0–500)** with an animated radial SVG gauge and the 6 official US EPA categories (**Good**, **Moderate**, **Unhealthy for Sensitive Groups**, **Unhealthy**, **Very Unhealthy**, **Hazardous**), alongside **European AQI (EEA)** kept strictly separate on its own scale.
   - Tracks **PM2.5**, **PM10**, **NO₂**, **O₃**, **SO₂**, **CO**, and **Dust** compared against WHO reference guidelines.
   - Interactive **24-hour trend chart** with toggleable metrics (US AQI, PM2.5, PM10) and cleanest/peak hour callouts.

2. **Global City Search & Geolocation**
   - Search any city worldwide via the **Open-Meteo Geocoding & Air Quality API** (no air-quality API key required).
   - Includes quick-pick popular cities, browser geolocation support, loading skeletons, and explicit error states.
   - **Never displays fake live data**—if the live API fails, an error banner with retry and optional demo switching is shown.

3. **Clearly Labeled Sample / Demo Mode**
   - Toggle **Demo Mode** at any time to explore all 6 US EPA AQI categories (*Clean Coastal Morning*, *Urban Rush Hour*, *Busy Corridor Haze*, *Winter Smog Episode*, *Valley Thermal Inversion*, and *Hazardous Smoke & Dust Alert*).
   - Always prominently badged as **SAMPLE / DEMO DATA**.

4. **Gemini AI Air Quality Assistant**
   - Server-side integration with the **Google Gemini API** (`GEMINI_API_KEY` stored safely in `.env` and never exposed in frontend code).
   - Explains AQI and pollutants in simple everyday language, tailored to audience profiles (*General*, *Family & Kids*, *Older Adults*, *Sensitive Airways*, *Outdoor Runner*).
   - Includes strict non-medical guardrails and an honest local data-summary mode when `GEMINI_API_KEY` is not yet configured.

5. **Health Recommendations**
   - Audience tabs for **General Users**, **Children**, and **Older Adults** with outdoor activity windows, mask guidance, and practical precautions.
   - Includes a clear non-medical disclaimer.

6. **Indoor Air Quality Guide**
   - Dynamic **Ventilation Advisor** tied to current outdoor AQI (*Open Windows Freely*, *Brief Timed Ventilation*, or *Keep Windows Closed & Filter*).
   - Covers ventilation strategy, dust control, and indoor pollution sources, plus a persistent **Home Clean-Air Checklist**.

7. **Eco-Friendly Lifestyle & Commute Calculator**
   - AQI-aware recommendations for public transport, cycling, carpooling, and low-emission daily habits.
   - Interactive **Weekly Commute Impact Estimator** calculating weekly and annual CO₂ reductions.

---

## Project Structure

```text
AirCare-AI/
├── app.py                     # Flask app factory & HTTP/API routes
├── config.py                  # Safe .env loader & runtime settings
├── requirements.txt           # Python dependencies
├── .env.example               # Template for environment variables
├── .gitignore
├── README.md
├── services/
│   ├── __init__.py
│   ├── air_quality.py         # Open-Meteo client, AQI tier mapping, demo scenarios
│   ├── gemini_assistant.py    # Server-side Gemini REST client & prompt builder
│   └── recommendations.py     # Health, indoor & eco guidance generator
├── templates/
│   └── index.html             # Responsive HTML5 application shell
├── static/
│   ├── css/
│   │   └── styles.css         # Dark navy/green/blue design system
│   └── js/
│       ├── api.js             # Backend API client
│       ├── charts.js          # SVG radial gauge & interactive 24h trend chart
│       └── app.js             # App state, search, demo mode, chat & calculators
└── tests/
    └── test_app.py            # Automated unit & API endpoint tests
```

---

## Setup & Installation

### Prerequisites
- **Python 3.10+** (tested on Python 3.13)
- Internet access for live Open-Meteo air quality data and Gemini API requests

### 1. Clone or open the project folder
```bash
cd AirCare-AI
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy `.env.example` to `.env` and add your Google Gemini API key:
```bash
copy .env.example .env   # Windows
# cp .env.example .env   # macOS / Linux
```
Edit `.env`:
```env
GEMINI_API_KEY=your_google_gemini_api_key_here
GEMINI_MODEL=gemini-3-flash-preview
HOST=0.0.0.0
PORT=5000
FLASK_DEBUG=false
```
> **Security Note:** Never commit `.env` or place `GEMINI_API_KEY` inside frontend HTML/JS files. All Gemini requests are proxied securely through `/api/assistant/chat`.

### 5. Run the application
```bash
python app.py
```
Open **http://127.0.0.1:5000** in your browser.

---

## Running Tests

Run the automated test suite using Python's built-in `unittest` runner:
```bash
python -m unittest discover -s tests -v
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serves the AirCare AI web application |
| `GET` | `/api/health` | Backend readiness, Gemini config status (boolean), popular cities & demo presets |
| `GET` | `/api/cities/search?q=<city>` | Searches global cities via Open-Meteo Geocoding |
| `GET` | `/api/air-quality?lat=<lat>&lon=<lon>&city=<name>` | Fetches live AQI, pollutants, 24h hourly forecast & tailored recommendations |
| `GET` | `/api/demo?scenario=<id>` | Returns clearly labeled sample/demo data (`good`, `moderate`, `poor`, `very_poor`, `severe`) |
| `POST` | `/api/assistant/chat` | Sends user question, profile & active AQI context to Gemini AI |

---

## Deploying to Render

1. Push this repository to GitHub (`.gitignore` excludes `.env`, API keys, `.venv/`, and caches).
2. Create a new **Web Service** on [Render](https://render.com/) connected to your repository:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 60` (also defined in `Procfile`)
3. In Render's **Environment** settings, add:
   - `GEMINI_API_KEY` = your Google AI Studio Gemini API key
   - `GEMINI_MODEL` = `gemini-3-flash-preview`
4. Deploy and check `/api/health` (`gemini_configured: true`).

