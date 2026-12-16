from __future__ import annotations

from contextlib import asynccontextmanager
from dataclasses import asdict
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

try:
    from backend.db import init_db, list_recent_simulations, save_recovery, save_simulation
    from backend.recovery_agent import build_recovery_plan
    from backend.risk_engine import calculate_miss_risk
except ModuleNotFoundError:
    from db import init_db, list_recent_simulations, save_recovery, save_simulation
    from recovery_agent import build_recovery_plan
    from risk_engine import calculate_miss_risk


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title="FogRail Guard API", version="1.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1|.*\.app\.github\.dev)(:\d+)?",
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

JUNCTIONS: dict[str, dict[str, float | str]] = {
    "NDLS": {"name": "New Delhi", "lat": 28.6419, "lon": 77.2194, "fallback_vis": 180.0},
    "CNB": {"name": "Kanpur Central", "lat": 26.4547, "lon": 80.3529, "fallback_vis": 140.0},
    "PRYJ": {"name": "Prayagraj Jn", "lat": 25.4326, "lon": 81.8346, "fallback_vis": 160.0},
    "DDU": {"name": "Pt. DD Upadhyaya Jn", "lat": 25.2797, "lon": 83.1186, "fallback_vis": 150.0},
    "ADI": {"name": "Ahmedabad Jn", "lat": 23.0279, "lon": 72.5706, "fallback_vis": 650.0},
    "BRC": {"name": "Vadodara Jn", "lat": 22.3106, "lon": 73.1809, "fallback_vis": 700.0},
}


class EvaluateRequest(BaseModel):
    junction: str = Field(default="CNB")
    leg1_delay_mins: float = Field(default=30, ge=0, le=720)
    fog_visibility_meters: float = Field(default=200, ge=0, le=5000)
    remaining_distance_km: float = Field(default=120, ge=0, le=2000)
    remaining_time_mins: float = Field(default=90, ge=0, le=1440)
    transfer_buffer_mins: float = Field(default=35, ge=0, le=360)
    station_complexity: str = Field(default="large")
    accessibility: str = Field(default="none")
    trials: int = Field(default=500, ge=50, le=5000)
    seed: int = Field(default=42)


class RecoverRequest(BaseModel):
    junction: str = Field(default="CNB")
    accessibility: str = Field(default="none")
    miss_probability: float = Field(default=0.0, ge=0.0, le=100.0)
    risk_level: str = Field(default="low")
    min_departure_delay: int = Field(default=15, ge=0, le=600)
    simulation_id: int | None = Field(default=None)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/live-weather")
async def live_weather(junction: str = "CNB") -> dict[str, object]:
    code = (junction or "CNB").upper().strip()
    meta = JUNCTIONS.get(code, JUNCTIONS["CNB"])
    visibility_m = float(meta["fallback_vis"])
    source = "fallback_winter_prior"

    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={meta['lat']}&longitude={meta['lon']}"
            "&hourly=visibility&forecast_days=1"
        )
        async with httpx.AsyncClient(timeout=5.0) as client:
            resp = await client.get(url)
            if resp.status_code == 200:
                hourly_vis = resp.json().get("hourly", {}).get("visibility", [])
                for val in hourly_vis:
                    if isinstance(val, (int, float)):
                        visibility_m = float(val)
                        source = "open_meteo"
                        break
    except Exception:
        pass

    return {
        "junction": code,
        "station_name": meta["name"],
        "visibility_meters": round(visibility_m, 1),
        "source": source,
    }


@app.post("/api/evaluate")
def evaluate(req: EvaluateRequest) -> dict[str, object]:
    result = calculate_miss_risk(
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
    payload = asdict(result)
    sim_id = save_simulation(
        junction=req.junction,
        request_payload=req.model_dump(),
        result_payload=payload,
    )
    payload["simulation_id"] = sim_id
    return payload


@app.post("/api/recover")
def recover(req: RecoverRequest) -> dict[str, object]:
    plan = build_recovery_plan(
        junction=req.junction,
        accessibility=req.accessibility,
        miss_probability=req.miss_probability,
        risk_level=req.risk_level,
        min_departure_delay=req.min_departure_delay,
    )
    payload = asdict(plan)
    rec_id = save_recovery(
        junction=req.junction,
        plan_payload=payload,
        simulation_id=req.simulation_id,
    )
    payload["recovery_id"] = rec_id
    return payload


@app.get("/api/history")
def history(limit: int = 20) -> dict[str, object]:
    records = list_recent_simulations(limit=limit)
    return {"count": len(records), "items": records}