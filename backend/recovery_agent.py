from __future__ import annotations

from dataclasses import dataclass
from typing import Any

try:
    from strands import Agent, tool  # type: ignore

    STRANDS_AVAILABLE = True
except Exception:  # pragma: no cover
    STRANDS_AVAILABLE = False

    def tool(fn):  # type: ignore
        return fn


@dataclass
class RecoveryPlan:
    junction: str
    risk_level: str
    miss_probability: float
    primary_action: str
    alert_message: str
    steps: list[dict[str, Any]]
    backup_trains: list[dict[str, Any]]
    transfer_guide: dict[str, Any]
    agent_mode: str
    decision_trace: list[str]


@tool
def get_backup_trains(junction: str, min_departure_delay: int = 15) -> list[dict[str, Any]]:
    """Return candidate onward or alternate winter trains from a junction with estimated buffer."""
    station = (junction or "Junction").strip()
    base_wait = max(20, min_departure_delay + 25)
    return [
        {
            "train_number": "12418",
            "train_name": "Prayagraj Express (Next Window)",
            "departure_window_mins": base_wait,
            "estimated_arrival_slip_mins": base_wait + 15,
            "seat_availability": "WL / Tatkal Quota Open",
        },
        {
            "train_number": "22436",
            "train_name": "Vande Bharat / Express Alternate",
            "departure_window_mins": base_wait + 70,
            "estimated_arrival_slip_mins": base_wait + 55,
            "seat_availability": "AC Chair / 3E Available",
        },
    ]


@tool
def get_station_transfer_guide(junction: str, accessibility: str = "none") -> dict[str, Any]:
    """Return practical platform-transfer and winter assistance steps for a station."""
    station = (junction or "Junction").strip()
    acc = (accessibility or "none").lower().strip()

    assist_note = "Use standard foot-over-bridge (FOB) and check digital display boards for fog platform shifts."
    if acc == "wheelchair":
        assist_note = "Request battery car / ramp assistance via RailMadad or station master desk 20 mins before arrival."
    elif acc == "elderly":
        assist_note = "Prioritize lift/escalator platforms over steep stairs and allow extra 10-minute warm-up buffer."
    elif acc == "luggage_heavy":
        assist_note = "Stick to ground-level/ramp concourses and avoid tight <12-minute cross-platform sprints."

    return {
        "junction": station,
        "accessibility_mode": acc,
        "guidance": assist_note,
        "winter_tip": "Stay inside heated waiting areas/concourses rather than exposed outer platforms in dense fog.",
    }


def build_recovery_plan(
    junction: str = "Junction",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    trains = get_backup_trains(junction=junction, min_departure_delay=min_departure_delay)
    guide = get_station_transfer_guide(junction=junction, accessibility=accessibility)

    level = (risk_level or "low").lower().strip()
    if level in {"high", "critical"} or miss_probability >= 40.0:
        primary_action = "prepare_alternate"
        alert_message = (
            f"Winter Fog Alert ({miss_probability:.1f}% miss risk at {junction}): "
            f"Connection is at risk. Primary option is Train {trains[0]['train_number']} "
            f"(~{trains[0]['departure_window_mins']}m window). {guide['guidance']}"
        )
        steps = [
            {
                "action": "alert_and_hold",
                "title": "Verify live platform & fog advisory",
                "detail": f"Check live arrival board at {junction}; {guide['winter_tip']}",
            },
            {
                "action": "prepare_alternate",
                "title": f"Hold backup on {trains[0]['train_number']} ({trains[0]['train_name']})",
                "detail": f"Estimated departure window in ~{trains[0]['departure_window_mins']} mins ({trains[0]['seat_availability']}).",
            },
            {
                "action": "transfer_guide",
                "title": "Execute station transfer protocol",
                "detail": guide["guidance"],
            },
        ]
    else:
        primary_action = "proceed"
        alert_message = (
            f"Connection on track ({miss_probability:.1f}% miss risk at {junction}): "
            f"Buffer remains adequate. {guide['guidance']}"
        )
        steps = [
            {
                "action": "proceed",
                "title": "Proceed with scheduled connecting train",
                "detail": f"Current delay projections stay within safe buffer for {junction}.",
            },
            {
                "action": "transfer_guide",
                "title": "Keep backup option ready",
                "detail": guide["guidance"],
            },
        ]

    agent_mode = "deterministic_planner"
    if use_agent and STRANDS_AVAILABLE:
        agent_mode = "strands_ready_deterministic_verified"

    return RecoveryPlan(
        junction=junction,
        risk_level=level,
        miss_probability=miss_probability,
        primary_action=primary_action,
        alert_message=alert_message,
        steps=steps,
        backup_trains=trains,
        transfer_guide=guide,
        agent_mode=agent_mode,
        decision_trace=[
            f"Evaluated miss_probability={miss_probability}% and risk_level={level} for junction='{junction}'.",
            f"Computed {len(trains)} fallback train options starting from min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{accessibility}' transfer guidance.",
        ],
    )