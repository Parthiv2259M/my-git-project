"""
app.py — FastAPI surface for FogRail Guard.

Endpoints:
  GET  /health
  GET  /api/live-weather -> Open-Meteo visibility
  POST /api/evaluate   -> risk engine
  POST /api/recover    -> recovery agent
"""

from __future__ import annotations

import os
import json
from datetime import datetime
from math import isfinite
from typing import Optional
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen
from zoneinfo import ZoneInfo

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from risk_engine import calculate_miss_risk, RiskResult
from recovery_agent import build_recovery_plan, RecoveryPlan


app = FastAPI(title="FogRail Guard", version="0.1.0")

_JUNCTION_COORDINATES = {
    "NDLS": (28.643, 77.219),
    "CNB": (26.4499, 80.3319),
    "PRYJ": (25.4358, 81.8463),
    "DDU": (25.281, 83.119),
    "ADI": (23.0225, 72.5714),
    "BRC": (22.311, 73.1813),
}

# ---- CORS for local Codespaces / dev ports -------------------------------
_origins_env = os.getenv("FOGRAIL_CORS_ORIGINS", "")
_allowed_origins = [o.strip() for o in _origins_env.split(",") if o.strip()]
# Common local dev / Codespaces patterns:
_default_origins = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://localhost:8080",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:8080",
]
# Codespaces forwarded origins look like https://<name>-<port>.app.github.dev
# We allow *.app.github.dev via regex.
app.add_middleware(
    CORSMiddleware,
    allow_origins=_allowed_origins or _default_origins,
    allow_origin_regex=r"https://.*\.app\.github\.dev",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---- Pydantic models -----------------------------------------------------

class EvaluateRequest(BaseModel):
    leg1_delay_mins: float = Field(..., ge=0, description="Delay already accrued on leg 1")
    fog_visibility_meters: float = Field(..., ge=0, description="Current fog visibility")
    remaining_distance_km: float = Field(..., ge=0, description="Distance remaining on current leg")
    remaining_time_mins: float = Field(..., ge=0, description="Nominal time remaining on current leg")
    transfer_buffer_mins: float = Field(..., ge=0, description="Scheduled buffer between trains")
    station_complexity: Optional[str] = Field(None, description="small|medium|large|mega")
    accessibility: Optional[str] = Field(None, description="Passenger accessibility need")
    trials: int = Field(500, ge=50, le=5000, description="Monte Carlo trial count")
    seed: Optional[int] = Field(42, description="RNG seed for reproducibility")


class EvaluateResponse(BaseModel):
    miss_probability: float
    projected_delay_mins: float
    p50_delay_mins: float
    p90_delay_mins: float
    histogram: list[int]
    risk_level: str
    confidence: float
    deterministic_delay_mins: float
    transfer_buffer_effective_mins: float
    trials: int


class RecoverRequest(BaseModel):
    junction: str = Field(..., description="Station / junction identifier")
    accessibility: str = Field("none", description="Passenger accessibility need")
    miss_probability: float = Field(..., ge=0, le=100)
    risk_level: str = Field(..., description="low|moderate|high|critical")
    min_departure_delay: int = Field(0, ge=0, description="Min delay for backup trains")
    use_agent: Optional[bool] = Field(None, description="Force Strands agent on/off")


class RecoverResponse(BaseModel):
    alert_message: str
    steps: list[dict]
    backup_trains: list[dict]
    transfer_guide: dict
    planner: str
    tool_trace: list[dict]


# ---- Endpoints -----------------------------------------------------------

@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": "fograil-guard",
        "version": app.version,
    }


@app.get("/api/live-weather")
def live_weather(junction: str = Query("CNB")) -> dict:
    station_code = junction.strip().upper()
    coordinates = _JUNCTION_COORDINATES.get(station_code)
    if coordinates is None:
        raise HTTPException(
            status_code=422,
            detail=f"Unsupported junction. Choose one of: {', '.join(_JUNCTION_COORDINATES)}.",
        )

    latitude, longitude = coordinates
    query = urlencode({
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "visibility",
        "timezone": "Asia/Kolkata",
        "forecast_days": 1,
    })
    url = f"https://api.open-meteo.com/v1/forecast?{query}"
    try:
        with urlopen(url, timeout=8) as response:
            weather = json.load(response)
    except (OSError, URLError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=502, detail="Could not retrieve live weather from Open-Meteo.") from exc

    if not isinstance(weather, dict):
        raise HTTPException(status_code=502, detail="Open-Meteo returned an invalid weather response.")
    hourly = weather.get("hourly")
    if not isinstance(hourly, dict):
        raise HTTPException(status_code=502, detail="Open-Meteo returned no hourly visibility data.")
    times = hourly.get("time", [])
    visibilities = hourly.get("visibility", [])
    if not isinstance(times, list) or not isinstance(visibilities, list):
        raise HTTPException(status_code=502, detail="Open-Meteo returned invalid hourly visibility data.")
    current_hour = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y-%m-%dT%H:00")
    try:
        index = times.index(current_hour)
        visibility = visibilities[index]
    except (ValueError, IndexError, TypeError):
        raise HTTPException(status_code=502, detail="Open-Meteo returned no current visibility observation.")
    if not isinstance(visibility, (int, float)) or not isfinite(visibility) or visibility < 0:
        raise HTTPException(status_code=502, detail="Open-Meteo returned an invalid visibility value.")

    return {
        "junction": station_code,
        "visibility_meters": visibility,
        "observed_at": times[index],
        "source": "Open-Meteo",
    }


@app.post("/api/evaluate", response_model=EvaluateResponse)
def evaluate(req: EvaluateRequest) -> EvaluateResponse:
    result: RiskResult = calculate_miss_risk(
        leg1_delay_mins=req.leg1_delay_mins,
        fog_visibility_meters=req.fog_visibility_meters,
        remaining_distance_km=req.remaining_distance_km,
        remaining_time_mins=req.remaining_time_mins,
        transfer_buffer_mins=req.transfer_buffer_mins,
        station_complexity=req.station_complexity,
        accessibility=req.accessibility,
        trials=req.trials,
        seed=req.seed,
    )
    return EvaluateResponse(**result.to_dict())


@app.post("/api/recover", response_model=RecoverResponse)
def recover(req: RecoverRequest) -> RecoverResponse:
    plan: RecoveryPlan = build_recovery_plan(
        junction=req.junction,
        accessibility=req.accessibility,
        miss_probability=req.miss_probability,
        risk_level=req.risk_level,
        min_departure_delay=req.min_departure_delay,
        use_agent=req.use_agent,
    )
    return RecoverResponse(**plan.to_dict())