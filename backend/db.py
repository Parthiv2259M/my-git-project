from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

DB_PATH = Path(__file__).resolve().parent / "fograil_guard.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS simulation_runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                junction TEXT NOT NULL,
                request_json TEXT NOT NULL,
                result_json TEXT NOT NULL,
                miss_probability REAL NOT NULL,
                risk_level TEXT NOT NULL
            );
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS recovery_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                simulation_id INTEGER,
                junction TEXT NOT NULL,
                primary_action TEXT NOT NULL,
                plan_json TEXT NOT NULL,
                FOREIGN KEY (simulation_id) REFERENCES simulation_runs(id) ON DELETE SET NULL
            );
            """
        )
        conn.commit()


def save_simulation(
    junction: str,
    request_payload: dict[str, Any],
    result_payload: dict[str, Any],
) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO simulation_runs (
                junction, request_json, result_json, miss_probability, risk_level
            ) VALUES (?, ?, ?, ?, ?);
            """,
            (
                junction.upper().strip(),
                json.dumps(request_payload),
                json.dumps(result_payload),
                float(result_payload.get("miss_probability", 0.0)),
                str(result_payload.get("risk_level", "low")),
            ),
        )
        conn.commit()
        return int(cur.lastrowid)


def save_recovery(
    junction: str,
    plan_payload: dict[str, Any],
    simulation_id: int | None = None,
) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO recovery_plans (
                simulation_id, junction, primary_action, plan_json
            ) VALUES (?, ?, ?, ?);
            """,
            (
                simulation_id,
                junction.upper().strip(),
                str(plan_payload.get("primary_action", "proceed")),
                json.dumps(plan_payload),
            ),
        )
        conn.commit()
        return int(cur.lastrowid)


def list_recent_simulations(limit: int = 20) -> list[dict[str, Any]]:
    safe_limit = max(1, min(100, int(limit)))
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT
                s.id,
                s.created_at,
                s.junction,
                s.miss_probability,
                s.risk_level,
                s.request_json,
                s.result_json,
                r.id AS recovery_id,
                r.primary_action,
                r.plan_json
            FROM simulation_runs s
            LEFT JOIN recovery_plans r ON r.simulation_id = s.id
            ORDER BY s.id DESC
            LIMIT ?;
            """,
            (safe_limit,),
        ).fetchall()

    items: list[dict[str, Any]] = []
    for row in rows:
        items.append(
            {
                "id": row["id"],
                "created_at": row["created_at"],
                "junction": row["junction"],
                "miss_probability": row["miss_probability"],
                "risk_level": row["risk_level"],
                "request": json.loads(row["request_json"]),
                "result": json.loads(row["result_json"]),
                "recovery": (
                    {
                        "id": row["recovery_id"],
                        "primary_action": row["primary_action"],
                        "plan": json.loads(row["plan_json"]),
                    }
                    if row["recovery_id"] is not None
                    else None
                ),
            }
        )
    return items