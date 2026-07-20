# AgriSense AI

AgriSense AI is a climate-aware agricultural decision-support web application designed to help rice farmers in Tamil Nadu understand short-term weather conditions and make more informed farm-management decisions.

The system combines farmer-provided crop context with live weather and forecast data to generate crop-stage validation, irrigation guidance, weekly weather insights, and rule-based weather-risk advisories through a simple web interface.

## Live Application

**Live Website:**  
https://agri-sense-seven.vercel.app/

AgriSense AI currently supports rice-focused assessments across all 38 districts of Tamil Nadu.

> **Note:** The backend is hosted on Render's free tier. If the service has been inactive, the first assessment request may take additional time while the backend starts.

---

## Purpose

Farmers can access weather forecasts from many sources, but raw weather information alone may not clearly answer practical questions such as:

- Is the selected crop stage reasonable for the crop's age?
- Is low rainfall expected in the coming days?
- Should field water availability be checked before irrigation decisions?
- Are high temperatures likely to create crop-stage-specific risk?
- What are the most important weather conditions to watch this week?

AgriSense AI is designed to bridge this gap by converting weather data and basic crop context into understandable agricultural decision support.

The objective is not to replace farmers, agronomists, or official agricultural advisories, but to provide an accessible screening and decision-support layer.

---

## Screenshots

### Farm Assessment

![AgriSense Farm Assessment](docs/screenshots/farm-assessment.png)

### Risk, Advisory and Irrigation Guidance

![AgriSense Risk and Advisory](docs/screenshots/advisory.png)

### Weekly Weather Outlook

![AgriSense Weather Outlook](docs/screenshots/weather-outlook.png)

---

## How AgriSense Works

The farmer provides three basic inputs:

1. District
2. Rice crop stage
3. Sowing date

AgriSense then processes the assessment through the following flow:

```text
Farmer Inputs
      |
      v
Crop Age Calculation
      |
      v
Crop Stage Consistency Validation
      |
      v
District Coordinate Lookup
      |
      v
Live Weather + 7-Day Forecast
      |
      v
Weather Intelligence Analysis
      |
      +-------------------+-------------------+
      |                   |                   |
      v                   v                   v
Irrigation Guidance   Weekly Outlook    Risk & Advisory
      |                   |                   |
      +-------------------+-------------------+
                          |
                          v
                Unified Farm Assessment
                          |
                          v
                Farmer Decision Support
```

---

## Key Features

### 1. Farm Context Assessment

The farmer selects:

- Tamil Nadu district
- Rice crop stage
- Sowing date

The system calculates the crop age automatically from the sowing date and builds the farm context used throughout the assessment.

---

### 2. Crop Age and Stage Consistency Validation

AgriSense checks whether the selected rice crop stage is broadly plausible for the calculated crop age.

For example, if a crop is only a few days old but the farmer selects **Flowering**, the system identifies the inconsistency.

Instead of generating potentially misleading stage-specific advice, AgriSense displays:

```text
Context Check Required
```

and asks the user to verify the sowing date and crop stage.

This validation acts as a safety layer before stage-specific advisories are generated.

---

### 3. Tamil Nadu District Coverage

AgriSense supports all **38 districts of Tamil Nadu** using representative geographic coordinates.

The selected district is mapped to latitude and longitude values, which are then used to retrieve location-specific weather information.

---

### 4. Live Weather Integration

AgriSense retrieves current weather conditions using the Open-Meteo weather service.

Current weather information includes:

- Temperature
- Humidity
- Precipitation
- Wind speed

This gives the farmer a quick view of current local weather conditions.

---

### 5. Seven-Day Weather Forecast

The application retrieves a detailed seven-day forecast containing:

- Maximum temperature
- Minimum temperature
- Expected rainfall
- Rain probability
- Maximum wind speed

The forecast is both displayed to the farmer and analyzed by the application's decision-support modules.

---

### 6. Irrigation Guidance

AgriSense analyzes near-term forecast rainfall to provide practical irrigation-related guidance.

Depending on expected rainfall, the system may provide guidance such as:

- Check field water availability
- Monitor before irrigating
- Consider expected rainfall before additional irrigation

The guidance is intentionally presented as **decision support rather than automatic irrigation instructions**, because actual irrigation requirements also depend on field-level factors such as soil conditions, water availability, and local farming practices.

---

### 7. Weekly Weather Outlook

AgriSense converts the seven-day forecast into a concise weekly summary.

The weekly outlook identifies information such as:

- Peak forecast temperature
- Expected seven-day rainfall
- Wettest forecast day
- Important weather conditions to watch

This helps users understand the most relevant signals without manually interpreting every forecast day.

---

### 8. Rule-Based Weather Risk Screening

AgriSense V1 includes rule-based screening for selected weather-related agricultural risks.

Current screening includes:

- Heat stress
- Heavy rain / waterlogging
- Dry spell

Where appropriate, risk detection also considers the selected crop stage.

For example, high forecast temperatures during a heat-sensitive rice stage such as Flowering can trigger a heat-stress advisory.

Each detected risk provides:

- Risk name
- Severity level
- Reason the risk was triggered
- Suggested action or management consideration

---

### 9. Overall Farm Assessment Status

AgriSense summarizes the assessment using clear status indicators.

Examples include:

**Stable**

No currently implemented stage-specific weather-risk rule requiring escalation has been triggered.

**High Attention**

A significant weather-related risk has been detected and should receive attention.

**Context Check Required**

The provided farm context appears inconsistent, so stage-specific advisories are withheld until the farmer verifies the input.

---

## Example Assessment Flow

Consider the following input:

```text
District: Madurai
Crop Stage: Flowering
Sowing Date: 20 May 2026
```

AgriSense performs the following process:

```text
Madurai selected
        |
        v
District coordinates retrieved
        |
        v
Crop age calculated
        |
        v
Flowering stage checked against crop age
        |
        v
Live weather retrieved
        |
        v
7-day forecast retrieved
        |
        v
Forecast analyzed
        |
        +--> Irrigation Guidance
        |
        +--> Weekly Weather Outlook
        |
        +--> Weather Risk Screening
        |
        v
Final Farm Assessment
```

If forecast temperatures exceed the configured heat-screening threshold during the Flowering stage, the system can flag:

```text
Heat Stress
Severity: High
```

and explain the weather condition that triggered the advisory.

---

## Technology Stack

### Frontend

- React
- Vite
- JavaScript
- CSS
- Lucide React icons

### Backend

- Python
- Flask
- Flask-CORS
- Requests
- Gunicorn

### External Weather Data

- Open-Meteo

### Deployment

- Vercel - Frontend hosting
- Render - Flask backend hosting
- GitHub - Source-code version control and deployment integration

---

## System Architecture

```text
                    USER
                      |
                      v
             React + Vite Frontend
                 (Vercel)
                      |
                      | HTTPS API Request
                      v
                Flask Backend
                  (Render)
                      |
          +-----------+------------+
          |                        |
          v                        v
District Coordinate          Open-Meteo API
     Lookup                        |
                                   v
                         Live Weather + Forecast
                                   |
                                   v
                    +-----------------------------+
                    | Crop Context Validation     |
                    | Irrigation Guidance         |
                    | Weekly Outlook              |
                    | Weather Risk Screening      |
                    +-----------------------------+
                                   |
                                   v
                         Unified Assessment
                                   |
                                   v
                           React Dashboard
```

---

## Project Structure

```text
AgriSense/
|
|-- backend/
|   |-- app.py
|   |-- requirements.txt
|   |
|   |-- data_access/
|   |   `-- district_lookup.py
|   |
|   |-- routes/
|   |   |-- advisory_routes.py
|   |   |-- assessment_routes.py
|   |   `-- weather_routes.py
|   |
|   `-- services/
|       |-- advisory_service.py
|       |-- crop_service.py
|       |-- irrigation_service.py
|       |-- weather_service.py
|       `-- weekly_outlook_service.py
|
|-- frontend/
|   |-- public/
|   |-- src/
|   |   |-- App.jsx
|   |   |-- App.css
|   |   |-- index.css
|   |   `-- main.jsx
|   |
|   |-- package.json
|   `-- vite.config.js
|
|-- docs/
|   `-- screenshots/
|       |-- farm-assessment.png
|       |-- advisory.png
|       `-- weather-outlook.png
|
|-- .gitignore
`-- README.md
```

---

## API Overview

The Flask backend exposes REST API endpoints used by the frontend.

### Health Check

```http
GET /api/health
```

Used to verify that the backend service is running.

### Districts

```http
GET /api/districts
```

Returns the supported Tamil Nadu districts.

### Farm Assessment

```http
POST /api/assess
```

Example request:

```json
{
  "district": "Madurai",
  "crop_stage": "Flowering",
  "sowing_date": "2026-05-20"
}
```

The assessment response combines:

- Farm context
- Crop age
- Crop-stage consistency check
- Current weather
- Seven-day forecast
- Irrigation guidance
- Weekly outlook
- Risk and advisory results

---

## Running the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/Harshanaa-07/AgriSense.git
cd AgriSense
```

---

### 2. Backend Setup

Navigate to the backend:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask backend:

```bash
python app.py
```

The local API will run at:

```text
http://127.0.0.1:5000
```

Test the health endpoint:

```text
http://127.0.0.1:5000/api/health
```

---

### 3. Frontend Setup

Open another terminal and navigate to:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

Open the local URL displayed by Vite in the browser.

---

## Frontend API Configuration

The frontend supports environment-based backend configuration.

```javascript
const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ||
  "http://127.0.0.1:5000/api";
```

For production deployment, the following environment variable is configured:

```text
VITE_API_BASE_URL
```

This allows the deployed Vercel frontend to communicate with the deployed Render backend while retaining localhost support during development.

---

## Deployment Architecture

```text
GitHub Repository
       |
       +----------------------+
       |                      |
       v                      v
    Render                  Vercel
   Backend                 Frontend
       |                      |
       |                      |
       +----------API---------+
                  |
                  v
              Open-Meteo
```

The frontend and backend are deployed independently from the same GitHub repository.

---

## Current Scope

AgriSense AI V1 currently focuses on:

- Rice farming
- Tamil Nadu
- 38-district geographic coverage
- Short-term weather-aware decision support
- Crop-stage consistency screening
- Irrigation guidance based primarily on forecast weather context
- Rule-based weather-risk screening

---

## Limitations

AgriSense is currently a prototype decision-support system and has several limitations.

- Weather information is based on external forecast data and representative district coordinates rather than individual farm GPS coordinates.
- Irrigation guidance does not currently use real-time field soil-moisture sensors.
- Crop-stage ranges are broad screening ranges and may vary depending on rice variety, cultivation method, and local agricultural conditions.
- Risk advisories are rule-based and cover selected weather-related risks rather than every possible agricultural risk.
- The system currently focuses only on rice and Tamil Nadu.
- The system should not be treated as a replacement for professional agronomic advice or official agricultural warnings.

---

## Future Improvements

Possible future enhancements include:

- GPS or village-level farm location
- Support for additional crops
- Soil type and soil-moisture integration
- Farm-specific irrigation recommendations
- Pest and disease risk screening
- Historical climate analysis
- Multilingual farmer interface
- Tamil language support
- Mobile-first farmer experience
- Government agricultural advisory integration
- Notification and alert system
- More advanced crop and weather intelligence models

---

## Design Principle

AgriSense follows a simple principle:

> Weather data becomes more useful when it is interpreted in the context of the farmer's crop, crop stage, location, and immediate farm decisions.

Instead of functioning only as another weather dashboard, AgriSense aims to turn weather information into understandable agricultural decision support.

---

## Disclaimer

AgriSense AI is an educational and prototype decision-support application.

The information and advisories generated by the system are intended for informational and screening purposes only. Actual farming decisions should also consider local field conditions, crop variety, soil characteristics, water availability, official weather warnings, and guidance from qualified agricultural professionals.

---

## Author

**Harshana S**

B.Tech Computer Science & Business Systems  
SASTRA Deemed University

---

## Live Demo

Try AgriSense AI:

https://agri-sense-seven.vercel.app/