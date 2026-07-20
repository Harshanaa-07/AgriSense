import { useEffect, useState } from "react";
import {
  Sprout,
  MapPin,
  CalendarDays,
  Thermometer,
  Droplets,
  CloudRain,
  Wind,
  ShieldCheck,
  Waves,
  TriangleAlert,
  CloudSun,
  CheckCircle2
} from "lucide-react";

import "./App.css";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:5000/api";

function App() {
  const [districts, setDistricts] = useState([]);
  const [selectedDistrict, setSelectedDistrict] =
    useState("Thanjavur");
  const [cropStage, setCropStage] = useState("Tillering");
  const [sowingDate, setSowingDate] = useState("");

  const [weatherData, setWeatherData] = useState(null);
  const [forecastData, setForecastData] = useState(null);
  const [advisoryData, setAdvisoryData] = useState(null);
  const [farmAssessment, setFarmAssessment] = useState(null);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // -------------------------------------------------
  // LOAD AVAILABLE DISTRICTS
  // -------------------------------------------------

  useEffect(() => {
    fetch(`${API_BASE_URL}/districts`)
      .then((response) => response.json())
      .then((data) => {
        if (data.success) {
          setDistricts(data.districts);
        }
      })
      .catch(() => {
        setError("Could not load districts.");
      });
  }, []);

  // -------------------------------------------------
  // RUN UNIFIED FARM ASSESSMENT
  // -------------------------------------------------

  const fetchFarmWeather = async () => {
    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API_BASE_URL}/assess`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          district: selectedDistrict,
          crop_stage: cropStage,
          sowing_date: sowingDate || null
        })
      });

      if (!response.ok) {
        throw new Error("Farm assessment request failed");
      }

      const data = await response.json();

      setFarmAssessment(data);

      setWeatherData({
        district: data.farm_context.district,
        weather: data.current_weather
      });

      setForecastData({
        forecast: data.forecast
      });

      setAdvisoryData({
        assessment: data.assessment
      });
    } catch (error) {
      setError("Farm assessment is temporarily unavailable.");
    } finally {
      setLoading(false);
    }
  };

  const formatStatus = (status) => {
    if (!status) return "Unknown";

    return status
      .replaceAll("_", " ")
      .replace(/\b\w/g, (letter) => letter.toUpperCase());
  };

  // -------------------------------------------------
  // PAGE
  // -------------------------------------------------

  return (
    <div className="app-shell">

      {/* HEADER */}

      <header className="topbar">
        <div className="brand">
          <div className="brand-mark">A</div>

          <div>
            <h1>AgriSense AI</h1>
            <p>Farm Decision Support</p>
          </div>
        </div>

        <div className="header-context">
          <span>Rice</span>
          <span className="context-dot"></span>
          <span>Tamil Nadu</span>
        </div>
      </header>

      <main className="dashboard">

        {/* INTRO */}

        <section className="welcome-section">
          <p className="eyebrow">SMART FARM ASSESSMENT</p>
          <h2>Make better decisions for your crop this week.</h2>
          <p className="welcome-copy">
            Combine crop stage, local weather, rainfall outlook,
            irrigation guidance, and risk screening in one farm
            assessment.
          </p>
        </section>

        {/* FARM INPUTS */}

        <section className="panel farm-input-panel">
          <div className="section-heading">
            <div>
              <p className="eyebrow">YOUR FARM</p>
              <h2>Farm Details</h2>
            </div>

            <p className="section-helper">
              Enter your current farm context to generate guidance.
            </p>
          </div>

          <div className="farm-form">
            <div className="form-field">
              <label htmlFor="district">District</label>

              <select
                id="district"
                value={selectedDistrict}
                onChange={(event) =>
                  setSelectedDistrict(event.target.value)
                }
              >
                {districts.map((district) => (
                  <option key={district} value={district}>
                    {district}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-field">
              <label htmlFor="cropStage">Rice Crop Stage</label>

              <select
                id="cropStage"
                value={cropStage}
                onChange={(event) =>
                  setCropStage(event.target.value)
                }
              >
                <option value="Nursery">Nursery</option>
                <option value="Transplanting">
                  Transplanting
                </option>
                <option value="Vegetative">Vegetative</option>
                <option value="Tillering">Tillering</option>
                <option value="Flowering">Flowering</option>
                <option value="Grain Filling">
                  Grain Filling
                </option>
                <option value="Maturity">Maturity</option>
              </select>
            </div>

            <div className="form-field">
              <label htmlFor="sowingDate">Sowing Date</label>

              <input
                id="sowingDate"
                type="date"
                value={sowingDate}
                max={new Date().toISOString().split("T")[0]}
                onChange={(event) =>
                  setSowingDate(event.target.value)
                }
              />
            </div>

            <button
              className="analyze-button"
              onClick={fetchFarmWeather}
              disabled={!sowingDate || loading}
            >
              {loading ? "Analyzing Farm..." : "Analyze Farm"}
            </button>
          </div>
        </section>

        {/* LOADING / ERROR */}

        {loading && (
          <div className="message-card loading-message">
            <strong>Analyzing farm conditions...</strong>
            <span>
              Checking crop context, weather, rainfall, and risks.
            </span>
          </div>
        )}

        {error && (
          <div className="message-card error-message">
            {error}
          </div>
        )}

        {/* ASSESSMENT RESULTS */}

        {!loading && farmAssessment && (
          <div className="results">

            {/* FARM OVERVIEW */}

            <section className="section-block">
              <div className="section-title-row">
                <div>
                  <p className="eyebrow">CURRENT ASSESSMENT</p>
                  <h2>Farm Overview</h2>
                </div>

                <span
                  className={`status-badge status-${farmAssessment.assessment.overall_status}`}
                >
                  {formatStatus(
                    farmAssessment.assessment.overall_status
                  )}
                </span>
              </div>

              <div className="overview-grid">
  <article className="metric-card">
    <div className="metric-label-row">
      <MapPin size={17} />
      <span className="metric-label">District</span>
    </div>

    <strong>
      {farmAssessment.farm_context.district}
    </strong>

    <span className="metric-detail">
      Tamil Nadu
    </span>
  </article>

  <article className="metric-card">
    <div className="metric-label-row">
      <CalendarDays size={17} />
      <span className="metric-label">Crop Age</span>
    </div>

    <strong>
      {farmAssessment.farm_context.crop_age_days} days
    </strong>

    <span className="metric-detail">
      Sown {farmAssessment.farm_context.sowing_date}
    </span>
  </article>

  <article className="metric-card">
    <div className="metric-label-row">
      <Sprout size={17} />
      <span className="metric-label">Current Stage</span>
    </div>

    <strong>
      {farmAssessment.farm_context.crop_stage}
    </strong>

    <span className="metric-detail">
      Rice crop
    </span>
  </article>

  {weatherData && (
    <article className="metric-card">
      <div className="metric-label-row">
        <Thermometer size={17} />
        <span className="metric-label">
          Current Weather
        </span>
      </div>

      <strong>
        {weatherData.weather.temperature_c} °C
      </strong>

      <span className="metric-detail">
        {weatherData.weather.humidity_percent}% humidity
      </span>
    </article>
  )}
</div>
            </section>

            {/* CONTEXT WARNING */}

            {farmAssessment?.crop_stage_check?.consistent ===
              false && (
              <section className="attention-card context-warning">
                <div>
                  <p className="eyebrow">CHECK FARM DETAILS</p>
                  <h2>Farm Context Needs Verification</h2>
                </div>

                <p>
                  {farmAssessment.crop_stage_check.message}
                </p>

                {farmAssessment.crop_stage_check
                  .expected_age_range_days && (
                  <p>
                    Typical screening range for{" "}
                    <strong>
                      {
                        farmAssessment.crop_stage_check
                          .selected_stage
                      }
                    </strong>
                    :{" "}
                    {
                      farmAssessment.crop_stage_check
                        .expected_age_range_days.minimum
                    }
                    –
                    {
                      farmAssessment.crop_stage_check
                        .expected_age_range_days.maximum
                    }{" "}
                    days.
                  </p>
                )}

                <p>
                  Check the sowing date and selected crop stage,
                  then analyze the farm again.
                </p>
              </section>
            )}

            {/* DECISION CARDS */}

            {farmAssessment?.crop_stage_check?.consistent !==
              false && (
              <section className="decision-grid">

                {/* RISK / ATTENTION */}

                <article className="decision-card">
                  <div className="card-heading">
  <p className="eyebrow">WHAT NEEDS ATTENTION</p>

  <div className="heading-with-icon">
    <ShieldCheck size={21} />
    <h2>Risk & Advisory</h2>
  </div>
</div>

                  {advisoryData &&
                  advisoryData.assessment.risks.length === 0 ? (
                    <div className="stable-message">
                      <strong>No active weather risks flagged</strong>
                      <p>
                        Current rules do not identify a
                        stage-specific weather risk requiring
                        immediate attention.
                      </p>
                    </div>
                  ) : (
                    advisoryData?.assessment.risks.map(
                      (risk, index) => (
                        <div className="risk-item" key={index}>
                          <div className="risk-title-row">
                            <strong>{risk.risk_name}</strong>

                            <span
                              className={`risk-level risk-${risk.level}`}
                            >
                              {risk.level}
                            </span>
                          </div>

                          <p>{risk.trigger_reason}</p>

                          <div className="action-box">
                            <span>Suggested action</span>
                            <p>{risk.suggested_action}</p>
                          </div>
                        </div>
                      )
                    )
                  )}
                </article>

                {/* IRRIGATION */}

                {farmAssessment?.irrigation_guidance?.available && (
                  <article className="decision-card irrigation-card">
                    <div className="card-heading">
  <p className="eyebrow">WATER DECISION</p>

  <div className="heading-with-icon">
    <Waves size={21} />
    <h2>Irrigation Guidance</h2>
  </div>
</div>

                    <strong className="guidance-headline">
                      {
                        farmAssessment.irrigation_guidance
                          .headline
                      }
                    </strong>

                    <p>
                      {farmAssessment.irrigation_guidance.reason}
                    </p>

                    <div className="rainfall-highlight">
                      <span>Next 3 days</span>
                      <strong>
                        {
                          farmAssessment.irrigation_guidance
                            .forecast_rainfall_3d_mm
                        }{" "}
                        mm
                      </strong>
                      <span>forecast rainfall</span>
                    </div>

                    <div className="action-box">
                      <span>Recommended consideration</span>
                      <p>
                        {
                          farmAssessment.irrigation_guidance
                            .suggested_action
                        }
                      </p>
                    </div>
                  </article>
                )}
              </section>
            )}

            {/* WEEKLY OUTLOOK */}

            {farmAssessment?.weekly_outlook?.available && (
              <section className="panel weekly-panel">
                <div className="section-heading">
                  <div>
                    <p className="eyebrow">NEXT 7 DAYS</p>
                    <h2>What to Watch This Week</h2>
                  </div>

                  <p className="section-helper">
                    Key weather signals that may affect farm
                    decisions.
                  </p>
                </div>

                <div className="weekly-summary-grid">
                  <div className="summary-stat">
                    <span>Peak Temperature</span>
                    <strong>
                      {
                        farmAssessment.weekly_outlook
                          .temperature_summary
                          .peak_temperature_c
                      }{" "}
                      °C
                    </strong>
                    <small>
                      {
                        farmAssessment.weekly_outlook
                          .temperature_summary.peak_date
                      }
                    </small>
                  </div>

                  <div className="summary-stat">
                    <span>7-Day Rainfall</span>
                    <strong>
                      {
                        farmAssessment.weekly_outlook
                          .rainfall_summary.total_7_day_mm
                      }{" "}
                      mm
                    </strong>
                    <small>Total expected</small>
                  </div>

                  <div className="summary-stat">
                    <span>Wettest Day</span>
                    <strong>
                      {
                        farmAssessment.weekly_outlook
                          .rainfall_summary
                          .highest_daily_rainfall_mm
                      }{" "}
                      mm
                    </strong>
                    <small>
                      {
                        farmAssessment.weekly_outlook
                          .rainfall_summary.wettest_date
                      }
                    </small>
                  </div>
                </div>

                {farmAssessment.weekly_outlook.watch_items
                  .length > 0 && (
                  <div className="watch-list">
                    {farmAssessment.weekly_outlook.watch_items.map(
                      (item, index) => (
                        <div className="watch-item" key={index}>
                          <span className="watch-type">
                            {formatStatus(item.type)}
                          </span>

                          <p>{item.message}</p>
                        </div>
                      )
                    )}
                  </div>
                )}
              </section>
            )}

            {/* LIVE WEATHER */}

            {weatherData && (
              <section className="panel weather-panel">
                <div className="section-heading">
                  <div>
                    <p className="eyebrow">RIGHT NOW</p>
                    <h2>Live Weather</h2>
                  </div>

                  <p className="data-source">
                    Open-Meteo · Live
                  </p>
                </div>

                <div className="weather-grid">
  <div className="weather-stat">
    <div className="weather-stat-label">
      <Thermometer size={17} />
      <span>Temperature</span>
    </div>

    <strong>
      {weatherData.weather.temperature_c} °C
    </strong>
  </div>

  <div className="weather-stat">
    <div className="weather-stat-label">
      <Droplets size={17} />
      <span>Humidity</span>
    </div>

    <strong>
      {weatherData.weather.humidity_percent}%
    </strong>
  </div>

  <div className="weather-stat">
    <div className="weather-stat-label">
      <CloudRain size={17} />
      <span>Precipitation</span>
    </div>

    <strong>
      {weatherData.weather.precipitation_mm} mm
    </strong>
  </div>

  <div className="weather-stat">
    <div className="weather-stat-label">
      <Wind size={17} />
      <span>Wind Speed</span>
    </div>

    <strong>
      {weatherData.weather.wind_speed_kmh} km/h
    </strong>
  </div>
</div>
              </section>
            )}

            {/* FORECAST */}

            {forecastData?.forecast?.available && (
              <section className="panel forecast-panel">
                <div className="section-heading">
                  <div>
                    <p className="eyebrow">DAILY OUTLOOK</p>
                    <h2>7-Day Weather Forecast</h2>
                  </div>

                  <p className="data-source">
                    Open-Meteo · Forecast
                  </p>
                </div>

                <div className="forecast-grid">
                  {forecastData.forecast.forecast.map((day) => (
                    <article
                      className="forecast-day"
                      key={day.date}
                    >
                      <strong className="forecast-date">
                        {day.date}
                      </strong>

                      <div className="forecast-temperature">
                        {day.max_temperature_c}°
                      </div>

                      <span className="forecast-min">
                        Low {day.min_temperature_c}°
                      </span>

                      <div className="forecast-details">
                        <span>
                          Rain {day.rainfall_mm} mm
                        </span>

                        <span>
                          Chance{" "}
                          {day.rain_probability_percent}%
                        </span>

                        <span>
                          Wind {day.max_wind_speed_kmh} km/h
                        </span>
                      </div>
                    </article>
                  ))}
                </div>
              </section>
            )}

          </div>
        )}

        {/* EMPTY STATE */}

        {!loading && !farmAssessment && (
          <section className="empty-state">
            <div className="empty-icon">A</div>

            <h2>Your farm assessment will appear here</h2>

            <p>
              Select your district, crop stage, and sowing date,
              then analyze the farm to see current conditions and
              decision guidance.
            </p>
          </section>
        )}

      </main>

      <footer className="footer">
        <span>AgriSense AI</span>
        <span>
          Weather-informed decision support for rice farming
        </span>
      </footer>
    </div>
  );
}

export default App;