import sqlite3
import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))

from app import app
from db import DB_PATH


def main() -> None:
    with TestClient(app) as client:
        r_health = client.get("/health")
        assert r_health.status_code == 200 and r_health.json()["status"] == "ok"

        r_weather = client.get("/api/live-weather?junction=NDLS")
        assert r_weather.status_code == 200
        assert "visibility_meters" in r_weather.json()

        r_eval = client.post(
            "/api/evaluate",
            json={
                "junction": "NDLS",
                "leg1_delay_mins": 45,
                "fog_visibility_meters": 150,
                "remaining_distance_km": 140,
                "remaining_time_mins": 100,
                "transfer_buffer_mins": 30,
                "station_complexity": "large",
                "accessibility": "elderly",
                "trials": 300,
                "seed": 42,
            },
        )
        assert r_eval.status_code == 200
        eval_json = r_eval.json()
        sim_id = eval_json.get("simulation_id")
        assert isinstance(sim_id, int) and sim_id > 0

        r_rec = client.post(
            "/api/recover",
            json={
                "junction": "NDLS",
                "accessibility": "elderly",
                "miss_probability": eval_json["miss_probability"],
                "risk_level": eval_json["risk_level"],
                "min_departure_delay": 15,
                "simulation_id": sim_id,
            },
        )
        assert r_rec.status_code == 200
        rec_json = r_rec.json()
        assert rec_json.get("recovery_id") is not None

        r_hist = client.get("/api/history?limit=5")
        assert r_hist.status_code == 200
        items = r_hist.json()["items"]
        assert len(items) >= 1
        assert items[0]["id"] == sim_id

    with sqlite3.connect(DB_PATH) as conn:
        linked = conn.execute(
            "SELECT simulation_id, junction FROM recovery_plans WHERE simulation_id = ?",
            (sim_id,),
        ).fetchone()
    assert linked is not None and linked[1] == "NDLS"

    print(f"[PASS] API & SQLite verified: simulation_id={sim_id}, recovery_id={rec_json['recovery_id']}, linked={linked}")


if __name__ == "__main__":
    main()