from __future__ import annotations

import math
import random
from typing import Any
from dataclasses import dataclass

@dataclass
class RiskResult:
    miss_probability: float
    projected_delay_mins: float
    deterministic_delay_mins: float
    p50_delay_mins: float
    p90_delay_mins: float
    transfer_buffer_effective_mins: float
    station_penalty_mins: int
    accessibility_penalty_mins: int
    slack_margin_mins: float
    fog_slowdown_factor: float
    should_alert: bool
    risk_level: str
    confidence: float
    trials: int
    histogram: list[dict[str, Any]]

STATION_PENALTY_MINS: dict[str, int] = {
    "small": 5,
    "medium": 10,
    "large": 18,
    "mega": 25,
}

ACCESSIBILITY_PENALTY_MINS: dict[str, int] = {
    "none": 0,
    "elderly": 10,
    "luggage_heavy": 8,
    "wheelchair": 15,
}


def _visibility_slowdown_factor(visibility_meters: float) -> float:
    """Ramps smoothly from 1.00x at >=1000m visibility up to 1.45x in dense zero-visibility fog."""
    vis = max(0.0, min(1000.0, float(visibility_meters)))
    if vis >= 1000.0:
        return 1.0
    # Non-linear curve: dense fog (<200m) causes sharper operational caution
    normalized = (1000.0 - vis) / 1000.0
    return round(1.0 + 0.45 * (normalized ** 1.35), 4)


def _build_histogram(samples: list[float], bins: int = 10) -> list[dict[str, Any]]:
    if not samples:
        return []
    low = min(samples)
    high = max(samples)
    if math.isclose(low, high):
        return [{"bin_index": 0, "range_min": round(low, 1), "range_max": round(high, 1), "count": len(samples)}]

    width = (high - low) / bins
    counts = [0] * bins
    for val in samples:
        idx = min(bins - 1, int((val - low) / width))
        counts[idx] += 1

    return [
        {
            "bin_index": i,
            "range_min": round(low + i * width, 1),
            "range_max": round(low + (i + 1) * width, 1),
            "count": counts[i],
        }
        for i in range(bins)
    ]


def _percentile(sorted_vals: list[float], pct: float) -> float:
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * (pct / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_vals[int(k)]
    return sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f)


def calculate_miss_risk(
    leg1_delay_mins: float,
    fog_visibility_meters: float,
    remaining_distance_km: float = 120.0,
    remaining_time_mins: float = 90.0,
    transfer_buffer_mins: float = 30.0,
    station_complexity: str = "large",
    accessibility: str = "none",
    trials: int = 500,
    seed: int = 42,
    bins: int = 10,
) -> dict[str, Any]:
    rng = random.Random(seed)

    station_key = station_complexity.lower().strip()
    access_key = accessibility.lower().strip()

    station_penalty = STATION_PENALTY_MINS.get(station_key, 12)
    access_penalty = ACCESSIBILITY_PENALTY_MINS.get(access_key, 0)
    effective_buffer = max(1.0, float(transfer_buffer_mins) - station_penalty - access_penalty)

    slowdown = _visibility_slowdown_factor(fog_visibility_meters)
    # Corridor distance & remaining travel time both contribute to additional fog friction
    distance_factor = 1.0 + min(0.35, max(0.0, remaining_distance_km) / 800.0)
    fog_added_mins = max(0.0, float(remaining_time_mins)) * (slowdown - 1.0) * distance_factor
    deterministic_delay = max(0.0, float(leg1_delay_mins) + fog_added_mins)

    # Higher visibility uncertainty in patchy fog (150m-500m) than near-zero or clear skies
    fog_uncertainty = 0.18 if fog_visibility_meters >= 800 else (0.30 if fog_visibility_meters >= 150 else 0.24)

    samples: list[float] = []
    missed_count = 0

    for _ in range(trials):
        # Sample corridor fog fluctuation around the reported visibility
        sampled_vis = max(20.0, min(1200.0, rng.gauss(fog_visibility_meters, 90.0)))
        sampled_slowdown = _visibility_slowdown_factor(sampled_vis)
        sampled_fog_add = max(0.0, float(remaining_time_mins)) * (sampled_slowdown - 1.0) * distance_factor

        sigma = max(4.0, deterministic_delay * fog_uncertainty)
        projected = max(0.0, rng.gauss(float(leg1_delay_mins) + sampled_fog_add, sigma))
        samples.append(projected)

        # Connection is missed when arrival slippage exceeds available effective transfer buffer
        if projected > effective_buffer:
            missed_count += 1

    sorted_samples = sorted(samples)
    miss_probability = round((missed_count / max(1, trials)) * 100.0, 1)
    p50_delay = round(_percentile(sorted_samples, 50), 1)
    p90_delay = round(_percentile(sorted_samples, 90), 1)
    projected_delay = round(sum(samples) / max(1, trials), 1)

    mean_val = projected_delay
    std_val = math.sqrt(sum((x - mean_val) ** 2 for x in samples) / max(1, trials))
    cv = (std_val / mean_val) if mean_val > 1e-6 else 0.0
    confidence = round(max(0.35, min(0.98, 1.0 - min(0.60, cv * 0.75))), 2)

    if miss_probability < 15.0:
        risk_level = "low"
    elif miss_probability < 40.0:
        risk_level = "moderate"
    elif miss_probability < 70.0:
        risk_level = "high"
    else:
        risk_level = "critical"

    slack_margin_mins = round(effective_buffer - p90_delay, 1)
    should_alert = miss_probability >= 40.0 or slack_margin_mins < 0

    return RiskResult(
        miss_probability=miss_probability,
        projected_delay_mins=projected_delay,
        deterministic_delay_mins=round(deterministic_delay, 1),
        p50_delay_mins=p50_delay,
        p90_delay_mins=p90_delay,
        transfer_buffer_effective_mins=round(effective_buffer, 1),
        station_penalty_mins=station_penalty,
        accessibility_penalty_mins=access_penalty,
        slack_margin_mins=slack_margin_mins,
        fog_slowdown_factor=slowdown,
        should_alert=should_alert,
        risk_level=risk_level,
        confidence=confidence,
        trials=trials,
        histogram=_build_histogram(sorted_samples, bins=bins),
    )