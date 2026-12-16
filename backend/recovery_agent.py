from __future__ import annotations

from dataclasses import dataclass
from typing import Any

try:
    from strands import tool  # type: ignore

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
    """Return onward or alternate trains from a winter fog junction."""
    station = (junction or "CNB").upper().strip()
    base_wait = max(20, int(min_departure_delay) + 25)
    return [
        {
            "train_number": "12418",
            "train_name": f"{station} Express (Next Departure Window)",
            "departure_window_mins": base_wait,
            "estimated_arrival_slip_mins": base_wait + 15,
            "seat_availability": "Current / Tatkal Window Open",
        },
        {
            "train_number": "22436",
            "train_name": f"{station} Superfast Alternate",
            "departure_window_mins": base_wait + 65,
            "estimated_arrival_slip_mins": base_wait + 50,
            "seat_availability": "3E / CC Available",
        },
    ]


@tool
def get_station_transfer_guide(junction: str, accessibility: str = "none") -> dict[str, Any]:
    """Return platform transfer instructions and winter comfort guidance for a station."""
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").lower().strip()

    guidance = "Check NTES/station display boards for platform shifts and use main foot-over-bridge."
    if acc == "wheelchair":
        guidance = "Request battery buggy or station ramp assistance 20 mins before arrival; avoid unassisted stairs."
    elif acc == "elderly":
        guidance = "Use lift/escalator platforms and add a 10-minute warm-up buffer before moving platforms."
    elif acc == "luggage_heavy":
        guidance = "Prefer low-level/ramp concourses and avoid short <12-minute platform changes."

    return {
        "junction": station,
        "accessibility_mode": acc,
        "guidance": guidance,
        "winter_tip": "Wait inside enclosed concourse or waiting room rather than exposed outer platforms in dense fog.",
    }


def build_recovery_plan(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").lower().strip()
    level = (risk_level or "low").lower().strip()

    trains = get_backup_trains(junction=station, min_departure_delay=min_departure_delay)
    guide = get_station_transfer_guide(junction=station, accessibility=acc)

    if level in {"high", "critical"} or miss_probability >= 40.0:
        primary_action = "prepare_alternate"
        alert_message = (
            f"Fog Alert at {station} ({miss_probability:.1f}% miss risk): "
            f"Consider backup Train {trains[0]['train_number']} (~{trains[0]['departure_window_mins']}m window). "
            f"{guide['guidance']}"
        )
        steps = [
            {
                "action": "verify_board",
                "title": f"Confirm live platform & fog advisory at {station}",
                "detail": guide["winter_tip"],
            },
            {
                "action": "prepare_alternate",
                "title": f"Hold backup option on Train {trains[0]['train_number']}",
                "detail": (
                    f"{trains[0]['train_name']} — ~{trains[0]['departure_window_mins']} mins window "
                    f"({trains[0]['seat_availability']})."
                ),
            },
            {
                "action": "transfer_guide",
                "title": "Follow station transfer guidance",
                "detail": guide["guidance"],
            },
        ]
    else:
        primary_action = "proceed"
        alert_message = (
            f"Connection on track at {station} ({miss_probability:.1f}% miss risk): "
            f"Buffer is within acceptable range. {guide['guidance']}"
        )
        steps = [
            {
                "action": "proceed",
                "title": "Proceed with scheduled connecting leg",
                "detail": f"Projected slippage stays within buffer for {station}.",
            },
            {
                "action": "transfer_guide",
                "title": "Keep fallback option handy",
                "detail": guide["guidance"],
            },
        ]

    agent_mode = "strands_tool_planner" if (use_agent and STRANDS_AVAILABLE) else "deterministic_planner"

    return RecoveryPlan(
        junction=station,
        risk_level=level,
        miss_probability=miss_probability,
        primary_action=primary_action,
        alert_message=alert_message,
        steps=steps,
        backup_trains=trains,
        transfer_guide=guide,
        agent_mode=agent_mode,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )