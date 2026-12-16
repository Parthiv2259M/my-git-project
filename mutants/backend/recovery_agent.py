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
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute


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
mutants_x_build_recovery_plan__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@_mutmut_mutated(mutants_x_build_recovery_plan__mutmut)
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


def x_build_recovery_plan__mutmut_orig(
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


def x_build_recovery_plan__mutmut_1(
    junction: str = "XXCNBXX",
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


def x_build_recovery_plan__mutmut_2(
    junction: str = "cnb",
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


def x_build_recovery_plan__mutmut_3(
    junction: str = "CNB",
    accessibility: str = "XXnoneXX",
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


def x_build_recovery_plan__mutmut_4(
    junction: str = "CNB",
    accessibility: str = "NONE",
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


def x_build_recovery_plan__mutmut_5(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 1.0,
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


def x_build_recovery_plan__mutmut_6(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "XXlowXX",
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


def x_build_recovery_plan__mutmut_7(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "LOW",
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


def x_build_recovery_plan__mutmut_8(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 16,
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


def x_build_recovery_plan__mutmut_9(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = False,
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


def x_build_recovery_plan__mutmut_10(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = None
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


def x_build_recovery_plan__mutmut_11(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").lower().strip()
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


def x_build_recovery_plan__mutmut_12(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction and "CNB").upper().strip()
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


def x_build_recovery_plan__mutmut_13(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "XXCNBXX").upper().strip()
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


def x_build_recovery_plan__mutmut_14(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "cnb").upper().strip()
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


def x_build_recovery_plan__mutmut_15(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = None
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


def x_build_recovery_plan__mutmut_16(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").upper().strip()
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


def x_build_recovery_plan__mutmut_17(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility and "none").lower().strip()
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


def x_build_recovery_plan__mutmut_18(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "XXnoneXX").lower().strip()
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


def x_build_recovery_plan__mutmut_19(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "NONE").lower().strip()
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


def x_build_recovery_plan__mutmut_20(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").lower().strip()
    level = None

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


def x_build_recovery_plan__mutmut_21(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").lower().strip()
    level = (risk_level or "low").upper().strip()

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


def x_build_recovery_plan__mutmut_22(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").lower().strip()
    level = (risk_level and "low").lower().strip()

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


def x_build_recovery_plan__mutmut_23(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").lower().strip()
    level = (risk_level or "XXlowXX").lower().strip()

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


def x_build_recovery_plan__mutmut_24(
    junction: str = "CNB",
    accessibility: str = "none",
    miss_probability: float = 0.0,
    risk_level: str = "low",
    min_departure_delay: int = 15,
    use_agent: bool = True,
) -> RecoveryPlan:
    station = (junction or "CNB").upper().strip()
    acc = (accessibility or "none").lower().strip()
    level = (risk_level or "LOW").lower().strip()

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


def x_build_recovery_plan__mutmut_25(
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

    trains = None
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


def x_build_recovery_plan__mutmut_26(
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

    trains = get_backup_trains(junction=None, min_departure_delay=min_departure_delay)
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


def x_build_recovery_plan__mutmut_27(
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

    trains = get_backup_trains(junction=station, min_departure_delay=None)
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


def x_build_recovery_plan__mutmut_28(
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

    trains = get_backup_trains(min_departure_delay=min_departure_delay)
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


def x_build_recovery_plan__mutmut_29(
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

    trains = get_backup_trains(junction=station, )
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


def x_build_recovery_plan__mutmut_30(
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
    guide = None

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


def x_build_recovery_plan__mutmut_31(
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
    guide = get_station_transfer_guide(junction=None, accessibility=acc)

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


def x_build_recovery_plan__mutmut_32(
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
    guide = get_station_transfer_guide(junction=station, accessibility=None)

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


def x_build_recovery_plan__mutmut_33(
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
    guide = get_station_transfer_guide(accessibility=acc)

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


def x_build_recovery_plan__mutmut_34(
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
    guide = get_station_transfer_guide(junction=station, )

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


def x_build_recovery_plan__mutmut_35(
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

    if level in {"high", "critical"} and miss_probability >= 40.0:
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


def x_build_recovery_plan__mutmut_36(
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

    if level not in {"high", "critical"} or miss_probability >= 40.0:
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


def x_build_recovery_plan__mutmut_37(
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

    if level in {"XXhighXX", "critical"} or miss_probability >= 40.0:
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


def x_build_recovery_plan__mutmut_38(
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

    if level in {"HIGH", "critical"} or miss_probability >= 40.0:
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


def x_build_recovery_plan__mutmut_39(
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

    if level in {"high", "XXcriticalXX"} or miss_probability >= 40.0:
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


def x_build_recovery_plan__mutmut_40(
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

    if level in {"high", "CRITICAL"} or miss_probability >= 40.0:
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


def x_build_recovery_plan__mutmut_41(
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

    if level in {"high", "critical"} or miss_probability > 40.0:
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


def x_build_recovery_plan__mutmut_42(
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

    if level in {"high", "critical"} or miss_probability >= 41.0:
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


def x_build_recovery_plan__mutmut_43(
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
        primary_action = None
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


def x_build_recovery_plan__mutmut_44(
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
        primary_action = "XXprepare_alternateXX"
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


def x_build_recovery_plan__mutmut_45(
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
        primary_action = "PREPARE_ALTERNATE"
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


def x_build_recovery_plan__mutmut_46(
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
        alert_message = None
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


def x_build_recovery_plan__mutmut_47(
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
            f"Consider backup Train {trains[1]['train_number']} (~{trains[0]['departure_window_mins']}m window). "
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


def x_build_recovery_plan__mutmut_48(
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
            f"Consider backup Train {trains[0]['XXtrain_numberXX']} (~{trains[0]['departure_window_mins']}m window). "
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


def x_build_recovery_plan__mutmut_49(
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
            f"Consider backup Train {trains[0]['TRAIN_NUMBER']} (~{trains[0]['departure_window_mins']}m window). "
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


def x_build_recovery_plan__mutmut_50(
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
            f"Consider backup Train {trains[0]['train_number']} (~{trains[1]['departure_window_mins']}m window). "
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


def x_build_recovery_plan__mutmut_51(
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
            f"Consider backup Train {trains[0]['train_number']} (~{trains[0]['XXdeparture_window_minsXX']}m window). "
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


def x_build_recovery_plan__mutmut_52(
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
            f"Consider backup Train {trains[0]['train_number']} (~{trains[0]['DEPARTURE_WINDOW_MINS']}m window). "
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


def x_build_recovery_plan__mutmut_53(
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
            f"{guide['XXguidanceXX']}"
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


def x_build_recovery_plan__mutmut_54(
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
            f"{guide['GUIDANCE']}"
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


def x_build_recovery_plan__mutmut_55(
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
        steps = None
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


def x_build_recovery_plan__mutmut_56(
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
                "XXactionXX": "verify_board",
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


def x_build_recovery_plan__mutmut_57(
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
                "ACTION": "verify_board",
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


def x_build_recovery_plan__mutmut_58(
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
                "action": "XXverify_boardXX",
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


def x_build_recovery_plan__mutmut_59(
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
                "action": "VERIFY_BOARD",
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


def x_build_recovery_plan__mutmut_60(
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
                "XXtitleXX": f"Confirm live platform & fog advisory at {station}",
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


def x_build_recovery_plan__mutmut_61(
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
                "TITLE": f"Confirm live platform & fog advisory at {station}",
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


def x_build_recovery_plan__mutmut_62(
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
                "XXdetailXX": guide["winter_tip"],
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


def x_build_recovery_plan__mutmut_63(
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
                "DETAIL": guide["winter_tip"],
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


def x_build_recovery_plan__mutmut_64(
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
                "detail": guide["XXwinter_tipXX"],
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


def x_build_recovery_plan__mutmut_65(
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
                "detail": guide["WINTER_TIP"],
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


def x_build_recovery_plan__mutmut_66(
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
                "XXactionXX": "prepare_alternate",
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


def x_build_recovery_plan__mutmut_67(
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
                "ACTION": "prepare_alternate",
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


def x_build_recovery_plan__mutmut_68(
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
                "action": "XXprepare_alternateXX",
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


def x_build_recovery_plan__mutmut_69(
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
                "action": "PREPARE_ALTERNATE",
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


def x_build_recovery_plan__mutmut_70(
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
                "XXtitleXX": f"Hold backup option on Train {trains[0]['train_number']}",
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


def x_build_recovery_plan__mutmut_71(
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
                "TITLE": f"Hold backup option on Train {trains[0]['train_number']}",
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


def x_build_recovery_plan__mutmut_72(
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
                "title": f"Hold backup option on Train {trains[1]['train_number']}",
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


def x_build_recovery_plan__mutmut_73(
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
                "title": f"Hold backup option on Train {trains[0]['XXtrain_numberXX']}",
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


def x_build_recovery_plan__mutmut_74(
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
                "title": f"Hold backup option on Train {trains[0]['TRAIN_NUMBER']}",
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


def x_build_recovery_plan__mutmut_75(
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
                "XXdetailXX": (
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


def x_build_recovery_plan__mutmut_76(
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
                "DETAIL": (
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


def x_build_recovery_plan__mutmut_77(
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
                    f"{trains[1]['train_name']} — ~{trains[0]['departure_window_mins']} mins window "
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


def x_build_recovery_plan__mutmut_78(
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
                    f"{trains[0]['XXtrain_nameXX']} — ~{trains[0]['departure_window_mins']} mins window "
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


def x_build_recovery_plan__mutmut_79(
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
                    f"{trains[0]['TRAIN_NAME']} — ~{trains[0]['departure_window_mins']} mins window "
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


def x_build_recovery_plan__mutmut_80(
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
                    f"{trains[0]['train_name']} — ~{trains[1]['departure_window_mins']} mins window "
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


def x_build_recovery_plan__mutmut_81(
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
                    f"{trains[0]['train_name']} — ~{trains[0]['XXdeparture_window_minsXX']} mins window "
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


def x_build_recovery_plan__mutmut_82(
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
                    f"{trains[0]['train_name']} — ~{trains[0]['DEPARTURE_WINDOW_MINS']} mins window "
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


def x_build_recovery_plan__mutmut_83(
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
                    f"({trains[1]['seat_availability']})."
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


def x_build_recovery_plan__mutmut_84(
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
                    f"({trains[0]['XXseat_availabilityXX']})."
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


def x_build_recovery_plan__mutmut_85(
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
                    f"({trains[0]['SEAT_AVAILABILITY']})."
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


def x_build_recovery_plan__mutmut_86(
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
                "XXactionXX": "transfer_guide",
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


def x_build_recovery_plan__mutmut_87(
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
                "ACTION": "transfer_guide",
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


def x_build_recovery_plan__mutmut_88(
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
                "action": "XXtransfer_guideXX",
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


def x_build_recovery_plan__mutmut_89(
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
                "action": "TRANSFER_GUIDE",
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


def x_build_recovery_plan__mutmut_90(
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
                "XXtitleXX": "Follow station transfer guidance",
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


def x_build_recovery_plan__mutmut_91(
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
                "TITLE": "Follow station transfer guidance",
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


def x_build_recovery_plan__mutmut_92(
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
                "title": "XXFollow station transfer guidanceXX",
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


def x_build_recovery_plan__mutmut_93(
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
                "title": "follow station transfer guidance",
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


def x_build_recovery_plan__mutmut_94(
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
                "title": "FOLLOW STATION TRANSFER GUIDANCE",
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


def x_build_recovery_plan__mutmut_95(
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
                "XXdetailXX": guide["guidance"],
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


def x_build_recovery_plan__mutmut_96(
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
                "DETAIL": guide["guidance"],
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


def x_build_recovery_plan__mutmut_97(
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
                "detail": guide["XXguidanceXX"],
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


def x_build_recovery_plan__mutmut_98(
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
                "detail": guide["GUIDANCE"],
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


def x_build_recovery_plan__mutmut_99(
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
        primary_action = None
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


def x_build_recovery_plan__mutmut_100(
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
        primary_action = "XXproceedXX"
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


def x_build_recovery_plan__mutmut_101(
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
        primary_action = "PROCEED"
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


def x_build_recovery_plan__mutmut_102(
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
        alert_message = None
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


def x_build_recovery_plan__mutmut_103(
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
            f"Buffer is within acceptable range. {guide['XXguidanceXX']}"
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


def x_build_recovery_plan__mutmut_104(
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
            f"Buffer is within acceptable range. {guide['GUIDANCE']}"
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


def x_build_recovery_plan__mutmut_105(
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
        steps = None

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


def x_build_recovery_plan__mutmut_106(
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
                "XXactionXX": "proceed",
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


def x_build_recovery_plan__mutmut_107(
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
                "ACTION": "proceed",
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


def x_build_recovery_plan__mutmut_108(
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
                "action": "XXproceedXX",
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


def x_build_recovery_plan__mutmut_109(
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
                "action": "PROCEED",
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


def x_build_recovery_plan__mutmut_110(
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
                "XXtitleXX": "Proceed with scheduled connecting leg",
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


def x_build_recovery_plan__mutmut_111(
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
                "TITLE": "Proceed with scheduled connecting leg",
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


def x_build_recovery_plan__mutmut_112(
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
                "title": "XXProceed with scheduled connecting legXX",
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


def x_build_recovery_plan__mutmut_113(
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
                "title": "proceed with scheduled connecting leg",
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


def x_build_recovery_plan__mutmut_114(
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
                "title": "PROCEED WITH SCHEDULED CONNECTING LEG",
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


def x_build_recovery_plan__mutmut_115(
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
                "XXdetailXX": f"Projected slippage stays within buffer for {station}.",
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


def x_build_recovery_plan__mutmut_116(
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
                "DETAIL": f"Projected slippage stays within buffer for {station}.",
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


def x_build_recovery_plan__mutmut_117(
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
                "XXactionXX": "transfer_guide",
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


def x_build_recovery_plan__mutmut_118(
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
                "ACTION": "transfer_guide",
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


def x_build_recovery_plan__mutmut_119(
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
                "action": "XXtransfer_guideXX",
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


def x_build_recovery_plan__mutmut_120(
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
                "action": "TRANSFER_GUIDE",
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


def x_build_recovery_plan__mutmut_121(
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
                "XXtitleXX": "Keep fallback option handy",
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


def x_build_recovery_plan__mutmut_122(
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
                "TITLE": "Keep fallback option handy",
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


def x_build_recovery_plan__mutmut_123(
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
                "title": "XXKeep fallback option handyXX",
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


def x_build_recovery_plan__mutmut_124(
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
                "title": "keep fallback option handy",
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


def x_build_recovery_plan__mutmut_125(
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
                "title": "KEEP FALLBACK OPTION HANDY",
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


def x_build_recovery_plan__mutmut_126(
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
                "XXdetailXX": guide["guidance"],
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


def x_build_recovery_plan__mutmut_127(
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
                "DETAIL": guide["guidance"],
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


def x_build_recovery_plan__mutmut_128(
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
                "detail": guide["XXguidanceXX"],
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


def x_build_recovery_plan__mutmut_129(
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
                "detail": guide["GUIDANCE"],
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


def x_build_recovery_plan__mutmut_130(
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

    agent_mode = None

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


def x_build_recovery_plan__mutmut_131(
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

    agent_mode = "strands_tool_planner" if (use_agent and STRANDS_AVAILABLE) and False else "deterministic_planner"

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


def x_build_recovery_plan__mutmut_132(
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

    agent_mode = "strands_tool_planner" if (use_agent and STRANDS_AVAILABLE) or True else "deterministic_planner"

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


def x_build_recovery_plan__mutmut_133(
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

    agent_mode = "XXstrands_tool_plannerXX" if (use_agent and STRANDS_AVAILABLE) else "deterministic_planner"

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


def x_build_recovery_plan__mutmut_134(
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

    agent_mode = "STRANDS_TOOL_PLANNER" if (use_agent and STRANDS_AVAILABLE) else "deterministic_planner"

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


def x_build_recovery_plan__mutmut_135(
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

    agent_mode = "strands_tool_planner" if (use_agent or STRANDS_AVAILABLE) else "deterministic_planner"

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


def x_build_recovery_plan__mutmut_136(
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

    agent_mode = "strands_tool_planner" if (use_agent and STRANDS_AVAILABLE) else "XXdeterministic_plannerXX"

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


def x_build_recovery_plan__mutmut_137(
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

    agent_mode = "strands_tool_planner" if (use_agent and STRANDS_AVAILABLE) else "DETERMINISTIC_PLANNER"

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


def x_build_recovery_plan__mutmut_138(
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
        junction=None,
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


def x_build_recovery_plan__mutmut_139(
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
        risk_level=None,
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


def x_build_recovery_plan__mutmut_140(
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
        miss_probability=None,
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


def x_build_recovery_plan__mutmut_141(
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
        primary_action=None,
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


def x_build_recovery_plan__mutmut_142(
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
        alert_message=None,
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


def x_build_recovery_plan__mutmut_143(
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
        steps=None,
        backup_trains=trains,
        transfer_guide=guide,
        agent_mode=agent_mode,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_144(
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
        backup_trains=None,
        transfer_guide=guide,
        agent_mode=agent_mode,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_145(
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
        transfer_guide=None,
        agent_mode=agent_mode,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_146(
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
        agent_mode=None,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_147(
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
        decision_trace=None,
    )


def x_build_recovery_plan__mutmut_148(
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


def x_build_recovery_plan__mutmut_149(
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


def x_build_recovery_plan__mutmut_150(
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


def x_build_recovery_plan__mutmut_151(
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


def x_build_recovery_plan__mutmut_152(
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


def x_build_recovery_plan__mutmut_153(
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
        backup_trains=trains,
        transfer_guide=guide,
        agent_mode=agent_mode,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_154(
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
        transfer_guide=guide,
        agent_mode=agent_mode,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_155(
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
        agent_mode=agent_mode,
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_156(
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
        decision_trace=[
            f"Junction={station}, risk_level={level}, miss_probability={miss_probability}%.",
            f"Evaluated {len(trains)} backup options with min_departure_delay={min_departure_delay}m.",
            f"Applied accessibility='{acc}' transfer rules.",
        ],
    )


def x_build_recovery_plan__mutmut_157(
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
        )

mutants_x_build_recovery_plan__mutmut['_mutmut_orig'] = x_build_recovery_plan__mutmut_orig # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_1'] = x_build_recovery_plan__mutmut_1 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_2'] = x_build_recovery_plan__mutmut_2 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_3'] = x_build_recovery_plan__mutmut_3 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_4'] = x_build_recovery_plan__mutmut_4 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_5'] = x_build_recovery_plan__mutmut_5 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_6'] = x_build_recovery_plan__mutmut_6 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_7'] = x_build_recovery_plan__mutmut_7 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_8'] = x_build_recovery_plan__mutmut_8 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_9'] = x_build_recovery_plan__mutmut_9 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_10'] = x_build_recovery_plan__mutmut_10 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_11'] = x_build_recovery_plan__mutmut_11 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_12'] = x_build_recovery_plan__mutmut_12 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_13'] = x_build_recovery_plan__mutmut_13 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_14'] = x_build_recovery_plan__mutmut_14 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_15'] = x_build_recovery_plan__mutmut_15 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_16'] = x_build_recovery_plan__mutmut_16 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_17'] = x_build_recovery_plan__mutmut_17 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_18'] = x_build_recovery_plan__mutmut_18 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_19'] = x_build_recovery_plan__mutmut_19 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_20'] = x_build_recovery_plan__mutmut_20 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_21'] = x_build_recovery_plan__mutmut_21 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_22'] = x_build_recovery_plan__mutmut_22 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_23'] = x_build_recovery_plan__mutmut_23 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_24'] = x_build_recovery_plan__mutmut_24 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_25'] = x_build_recovery_plan__mutmut_25 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_26'] = x_build_recovery_plan__mutmut_26 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_27'] = x_build_recovery_plan__mutmut_27 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_28'] = x_build_recovery_plan__mutmut_28 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_29'] = x_build_recovery_plan__mutmut_29 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_30'] = x_build_recovery_plan__mutmut_30 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_31'] = x_build_recovery_plan__mutmut_31 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_32'] = x_build_recovery_plan__mutmut_32 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_33'] = x_build_recovery_plan__mutmut_33 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_34'] = x_build_recovery_plan__mutmut_34 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_35'] = x_build_recovery_plan__mutmut_35 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_36'] = x_build_recovery_plan__mutmut_36 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_37'] = x_build_recovery_plan__mutmut_37 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_38'] = x_build_recovery_plan__mutmut_38 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_39'] = x_build_recovery_plan__mutmut_39 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_40'] = x_build_recovery_plan__mutmut_40 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_41'] = x_build_recovery_plan__mutmut_41 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_42'] = x_build_recovery_plan__mutmut_42 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_43'] = x_build_recovery_plan__mutmut_43 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_44'] = x_build_recovery_plan__mutmut_44 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_45'] = x_build_recovery_plan__mutmut_45 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_46'] = x_build_recovery_plan__mutmut_46 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_47'] = x_build_recovery_plan__mutmut_47 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_48'] = x_build_recovery_plan__mutmut_48 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_49'] = x_build_recovery_plan__mutmut_49 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_50'] = x_build_recovery_plan__mutmut_50 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_51'] = x_build_recovery_plan__mutmut_51 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_52'] = x_build_recovery_plan__mutmut_52 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_53'] = x_build_recovery_plan__mutmut_53 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_54'] = x_build_recovery_plan__mutmut_54 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_55'] = x_build_recovery_plan__mutmut_55 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_56'] = x_build_recovery_plan__mutmut_56 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_57'] = x_build_recovery_plan__mutmut_57 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_58'] = x_build_recovery_plan__mutmut_58 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_59'] = x_build_recovery_plan__mutmut_59 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_60'] = x_build_recovery_plan__mutmut_60 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_61'] = x_build_recovery_plan__mutmut_61 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_62'] = x_build_recovery_plan__mutmut_62 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_63'] = x_build_recovery_plan__mutmut_63 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_64'] = x_build_recovery_plan__mutmut_64 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_65'] = x_build_recovery_plan__mutmut_65 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_66'] = x_build_recovery_plan__mutmut_66 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_67'] = x_build_recovery_plan__mutmut_67 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_68'] = x_build_recovery_plan__mutmut_68 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_69'] = x_build_recovery_plan__mutmut_69 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_70'] = x_build_recovery_plan__mutmut_70 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_71'] = x_build_recovery_plan__mutmut_71 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_72'] = x_build_recovery_plan__mutmut_72 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_73'] = x_build_recovery_plan__mutmut_73 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_74'] = x_build_recovery_plan__mutmut_74 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_75'] = x_build_recovery_plan__mutmut_75 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_76'] = x_build_recovery_plan__mutmut_76 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_77'] = x_build_recovery_plan__mutmut_77 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_78'] = x_build_recovery_plan__mutmut_78 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_79'] = x_build_recovery_plan__mutmut_79 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_80'] = x_build_recovery_plan__mutmut_80 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_81'] = x_build_recovery_plan__mutmut_81 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_82'] = x_build_recovery_plan__mutmut_82 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_83'] = x_build_recovery_plan__mutmut_83 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_84'] = x_build_recovery_plan__mutmut_84 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_85'] = x_build_recovery_plan__mutmut_85 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_86'] = x_build_recovery_plan__mutmut_86 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_87'] = x_build_recovery_plan__mutmut_87 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_88'] = x_build_recovery_plan__mutmut_88 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_89'] = x_build_recovery_plan__mutmut_89 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_90'] = x_build_recovery_plan__mutmut_90 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_91'] = x_build_recovery_plan__mutmut_91 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_92'] = x_build_recovery_plan__mutmut_92 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_93'] = x_build_recovery_plan__mutmut_93 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_94'] = x_build_recovery_plan__mutmut_94 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_95'] = x_build_recovery_plan__mutmut_95 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_96'] = x_build_recovery_plan__mutmut_96 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_97'] = x_build_recovery_plan__mutmut_97 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_98'] = x_build_recovery_plan__mutmut_98 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_99'] = x_build_recovery_plan__mutmut_99 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_100'] = x_build_recovery_plan__mutmut_100 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_101'] = x_build_recovery_plan__mutmut_101 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_102'] = x_build_recovery_plan__mutmut_102 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_103'] = x_build_recovery_plan__mutmut_103 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_104'] = x_build_recovery_plan__mutmut_104 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_105'] = x_build_recovery_plan__mutmut_105 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_106'] = x_build_recovery_plan__mutmut_106 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_107'] = x_build_recovery_plan__mutmut_107 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_108'] = x_build_recovery_plan__mutmut_108 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_109'] = x_build_recovery_plan__mutmut_109 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_110'] = x_build_recovery_plan__mutmut_110 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_111'] = x_build_recovery_plan__mutmut_111 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_112'] = x_build_recovery_plan__mutmut_112 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_113'] = x_build_recovery_plan__mutmut_113 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_114'] = x_build_recovery_plan__mutmut_114 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_115'] = x_build_recovery_plan__mutmut_115 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_116'] = x_build_recovery_plan__mutmut_116 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_117'] = x_build_recovery_plan__mutmut_117 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_118'] = x_build_recovery_plan__mutmut_118 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_119'] = x_build_recovery_plan__mutmut_119 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_120'] = x_build_recovery_plan__mutmut_120 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_121'] = x_build_recovery_plan__mutmut_121 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_122'] = x_build_recovery_plan__mutmut_122 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_123'] = x_build_recovery_plan__mutmut_123 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_124'] = x_build_recovery_plan__mutmut_124 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_125'] = x_build_recovery_plan__mutmut_125 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_126'] = x_build_recovery_plan__mutmut_126 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_127'] = x_build_recovery_plan__mutmut_127 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_128'] = x_build_recovery_plan__mutmut_128 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_129'] = x_build_recovery_plan__mutmut_129 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_130'] = x_build_recovery_plan__mutmut_130 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_131'] = x_build_recovery_plan__mutmut_131 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_132'] = x_build_recovery_plan__mutmut_132 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_133'] = x_build_recovery_plan__mutmut_133 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_134'] = x_build_recovery_plan__mutmut_134 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_135'] = x_build_recovery_plan__mutmut_135 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_136'] = x_build_recovery_plan__mutmut_136 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_137'] = x_build_recovery_plan__mutmut_137 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_138'] = x_build_recovery_plan__mutmut_138 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_139'] = x_build_recovery_plan__mutmut_139 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_140'] = x_build_recovery_plan__mutmut_140 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_141'] = x_build_recovery_plan__mutmut_141 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_142'] = x_build_recovery_plan__mutmut_142 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_143'] = x_build_recovery_plan__mutmut_143 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_144'] = x_build_recovery_plan__mutmut_144 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_145'] = x_build_recovery_plan__mutmut_145 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_146'] = x_build_recovery_plan__mutmut_146 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_147'] = x_build_recovery_plan__mutmut_147 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_148'] = x_build_recovery_plan__mutmut_148 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_149'] = x_build_recovery_plan__mutmut_149 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_150'] = x_build_recovery_plan__mutmut_150 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_151'] = x_build_recovery_plan__mutmut_151 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_152'] = x_build_recovery_plan__mutmut_152 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_153'] = x_build_recovery_plan__mutmut_153 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_154'] = x_build_recovery_plan__mutmut_154 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_155'] = x_build_recovery_plan__mutmut_155 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_156'] = x_build_recovery_plan__mutmut_156 # type: ignore # mutmut generated
mutants_x_build_recovery_plan__mutmut['x_build_recovery_plan__mutmut_157'] = x_build_recovery_plan__mutmut_157 # type: ignore # mutmut generated