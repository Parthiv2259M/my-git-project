"""
recovery_agent.py — Recovery planner with Strands Agents + graceful fallback.

If strands_agents is unavailable OR no LLM API key is configured, we fall back
to a deterministic rule-based planner that still produces the same structured
output. This keeps the demo self-contained in Codespaces.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, asdict, field
from typing import Any

# ---- Optional strands-agents import --------------------------------------
try:
    from strands import Agent  # type: ignore
    from strands.tools import tool as strands_tool  # type: ignore
    _STRANDS_AVAILABLE = True
except Exception:  # pragma: no cover
    _STRANDS_AVAILABLE = False

    def strands_tool(fn):  # type: ignore
        """No-op decorator when strands-agents isn't installed."""
        return fn


def _llm_key_present() -> bool:
    for env in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY",
                "AWS_ACCESS_KEY_ID", "STRANDS_LLM_API_KEY"):
        if os.getenv(env):
            return True
    return False


# ---- Tool implementations ------------------------------------------------

# Static demo datasets (replace with live feeds in production)
_BACKUP_TRAINS_DB: dict[str, list[dict[str, Any]]] = {
    "default": [
        {"train_id": "IR-2041", "departure_delay_mins": 5,
         "platform": "3B", "operator": "Regional"},
        {"train_id": "IR-2058", "departure_delay_mins": 12,
         "platform": "5A", "operator": "Regional"},
        {"train_id": "EXP-1180", "departure_delay_mins": 22,
         "platform": "7C", "operator": "Express"},
    ],
    "central": [
        {"train_id": "IR-2041", "departure_delay_mins": 5,
         "platform": "3B", "operator": "Regional"},
        {"train_id": "EXP-1180", "departure_delay_mins": 22,
         "platform": "7C", "operator": "Express"},
        {"train_id": "NIGHT-0090", "departure_delay_mins": 40,
         "platform": "1A", "operator": "Night"},
    ],
    "north": [
        {"train_id": "IR-3102", "departure_delay_mins": 8,
         "platform": "2A", "operator": "Regional"},
        {"train_id": "IR-3120", "departure_delay_mins": 15,
         "platform": "4B", "operator": "Regional"},
    ],
}

_TRANSFER_GUIDES: dict[str, dict[str, str]] = {
    "default": {
        "step": "From platform, follow signage to main concourse; allow 4–6 minutes.",
        "accessibility": "Elevators near Platform 3 and Platform 5; ask staff at info desk.",
    },
    "central": {
        "step": "Take escalator from platform to Level 1; follow overhead signs to next platform.",
        "accessibility": "Step-free route via South Elevator (Platform 3 → Concourse → Platform 7).",
    },
    "north": {
        "step": "Walk along Platform 2 to underpass, then up to Platform 4.",
        "accessibility": "Lift on Platform 2 (north end) connects directly to Platform 4 bridge.",
    },
}


@strands_tool
def get_backup_trains(junction: str, min_departure_delay: int = 0) -> list[dict[str, Any]]:
    """
    Return backup trains from `junction` whose departure delay >= min_departure_delay.
    """
    key = (junction or "default").lower()
    options = _BACKUP_TRAINS_DB.get(key, _BACKUP_TRAINS_DB["default"])
    return [t for t in options if t["departure_delay_mins"] >= int(min_departure_delay)]


@strands_tool
def get_station_transfer_guide(junction: str, accessibility: str = "none") -> dict[str, str]:
    """
    Return walking + accessibility guidance for transferring at `junction`.
    """
    key = (junction or "default").lower()
    guide = _TRANSFER_GUIDES.get(key, _TRANSFER_GUIDES["default"])
    acc = (accessibility or "none").lower()
    if acc in ("none", "standard"):
        detail = guide["step"]
    else:
        detail = guide["accessibility"]
    return {
        "junction": junction or "default",
        "accessibility": acc,
        "instructions": detail,
    }


# ---- Structured output model --------------------------------------------

@dataclass
class RecoveryPlan:
    alert_message: str
    steps: list[dict[str, Any]] = field(default_factory=list)
    backup_trains: list[dict[str, Any]] = field(default_factory=list)
    transfer_guide: dict[str, str] = field(default_factory=dict)
    planner: str = "deterministic_fallback"
    tool_trace: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---- Planner -------------------------------------------------------------

def _deterministic_plan(
    junction: str,
    accessibility: str,
    miss_probability: float,
    risk_level: str,
    min_departure_delay: int,
) -> RecoveryPlan:
    backups = get_backup_trains(junction, min_departure_delay)
    guide = get_station_transfer_guide(junction, accessibility)
    tool_trace = [
        {
            "tool": "get_backup_trains",
            "inputs": {"junction": junction, "min_departure_delay": min_departure_delay},
            "output_summary": (
                f"{len(backups)} backup train(s): "
                f"{', '.join(train['train_id'] for train in backups) or 'none'}"
            ),
        },
        {
            "tool": "get_station_transfer_guide",
            "inputs": {"junction": junction, "accessibility": accessibility},
            "output_summary": guide["instructions"],
        },
    ]

    steps: list[dict[str, Any]] = []
    if miss_probability >= 70 or risk_level in ("high", "critical"):
        steps.append({
            "order": 1,
            "action": "rebook",
            "detail": f"Rebook onto next available train at {junction or 'junction'}.",
        })
    elif miss_probability >= 40:
        steps.append({
            "order": 1,
            "action": "prepare_alternate",
            "detail": "Keep alternate train as backup; head to transfer point now.",
        })
    else:
        steps.append({
            "order": 1,
            "action": "proceed",
            "detail": "Proceed to scheduled transfer; monitor platform updates.",
        })

    steps.append({
        "order": 2,
        "action": "transfer_guide",
        "detail": guide["instructions"],
    })

    if backups:
        best = backups[0]
        steps.append({
            "order": 3,
            "action": "board_backup",
            "detail": (f"Board {best['train_id']} from Platform {best['platform']} "
                       f"(+{best['departure_delay_mins']} min delay)."),
        })

    if risk_level in ("high", "critical"):
        alert = (f"⚠️ High risk of missed connection at {junction or 'junction'} "
                 f"({miss_probability:.0f}% chance). Recovery plan ready.")
    elif risk_level == "moderate":
        alert = (f"⚡ Moderate risk at {junction or 'junction'} "
                 f"({miss_probability:.0f}%). Consider backup train.")
    else:
        alert = (f"✅ Low risk at {junction or 'junction'} "
                 f"({miss_probability:.0f}%). Continue as planned.")

    return RecoveryPlan(
        alert_message=alert,
        steps=steps,
        backup_trains=backups,
        transfer_guide=guide,
        planner="deterministic_fallback",
        tool_trace=tool_trace,
    )


def _strands_plan(
    junction: str,
    accessibility: str,
    miss_probability: float,
    risk_level: str,
    min_departure_delay: int,
) -> RecoveryPlan:
    """
    Use Strands Agent with our tools to reason about recovery.
    Falls back to deterministic plan if anything fails.
    """
    tool_trace: list[dict[str, Any]] = []
    tool_outputs: dict[str, Any] = {}

    def traced_backup_trains(junction: str, min_departure_delay: int = 0) -> list[dict[str, Any]]:
        result = get_backup_trains(junction, min_departure_delay)
        tool_outputs["get_backup_trains"] = result
        tool_trace.append({
            "tool": "get_backup_trains",
            "inputs": {"junction": junction, "min_departure_delay": min_departure_delay},
            "output_summary": (
                f"{len(result)} backup train(s): "
                f"{', '.join(train['train_id'] for train in result) or 'none'}"
            ),
        })
        return result

    def traced_transfer_guide(junction: str, accessibility: str = "none") -> dict[str, str]:
        result = get_station_transfer_guide(junction, accessibility)
        tool_outputs["get_station_transfer_guide"] = result
        tool_trace.append({
            "tool": "get_station_transfer_guide",
            "inputs": {"junction": junction, "accessibility": accessibility},
            "output_summary": result["instructions"],
        })
        return result

    traced_backup_trains.__name__ = "get_backup_trains"
    traced_transfer_guide.__name__ = "get_station_transfer_guide"
    traced_backup_trains.__doc__ = get_backup_trains.__doc__
    traced_transfer_guide.__doc__ = get_station_transfer_guide.__doc__

    try:
        agent = Agent(
            tools=[strands_tool(traced_backup_trains), strands_tool(traced_transfer_guide)],
            system_prompt=(
                "You are FogRail Guard, a rail recovery assistant. "
                "Use the provided tools to fetch backup trains and transfer "
                "guidance, then produce a concise recovery plan."
            ),
        )
        prompt = (
            f"Junction: {junction}. Accessibility: {accessibility}. "
            f"Miss probability: {miss_probability:.1f}% (risk={risk_level}). "
            f"Minimum acceptable departure delay for backups: {min_departure_delay} min. "
            "Call get_backup_trains and get_station_transfer_guide, then summarize "
            "an ordered recovery plan and an alert message."
        )
        result = agent(prompt)
        text = str(result)

        # We still return structured data from tools for consistency
        backups = tool_outputs.get("get_backup_trains")
        if backups is None:
            backups = traced_backup_trains(junction, min_departure_delay)
        guide = tool_outputs.get("get_station_transfer_guide")
        if guide is None:
            guide = traced_transfer_guide(junction, accessibility)
        return RecoveryPlan(
            alert_message=text.strip()[:500] if text else "Recovery plan generated.",
            steps=[{"order": 1, "action": "agent_plan", "detail": text.strip()[:1000]}],
            backup_trains=backups,
            transfer_guide=guide,
            planner="strands_agent",
            tool_trace=tool_trace,
        )
    except Exception as exc:  # pragma: no cover
        plan = _deterministic_plan(
            junction, accessibility, miss_probability, risk_level, min_departure_delay
        )
        plan.tool_trace = tool_trace + plan.tool_trace
        plan.alert_message = f"[agent fallback: {type(exc).__name__}] {plan.alert_message}"
        return plan


def build_recovery_plan(
    junction: str,
    accessibility: str,
    miss_probability: float,
    risk_level: str,
    min_departure_delay: int = 0,
    use_agent: bool | None = None,
) -> RecoveryPlan:
    """
    Public entry point. Chooses Strands Agent if available & configured,
    otherwise deterministic planner.
    """
    if use_agent is None:
        use_agent = _STRANDS_AVAILABLE and _llm_key_present()

    if use_agent and _STRANDS_AVAILABLE:
        return _strands_plan(
            junction, accessibility, miss_probability, risk_level, min_departure_delay
        )
    return _deterministic_plan(
        junction, accessibility, miss_probability, risk_level, min_departure_delay
    )