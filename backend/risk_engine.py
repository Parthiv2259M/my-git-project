"""
risk_engine.py — Deterministic + Monte Carlo risk estimation for missed transfers.

Design goals:
- Deterministic base estimate (reproducible, explainable)
- Monte Carlo overlay (500 trials) for probabilistic confidence
- Pure functions, no I/O, easily testable
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, asdict
from typing import Literal

RiskLevel = Literal["low", "moderate", "high", "critical"]

# Tunable constants (kept module-level so tests / configs can override)
MONTE_CARLO_TRIALS = 500
FOG_SLOWDOWN_FACTOR = 0.35      # worst-case speed reduction at 0m visibility
FOG_REFERENCE_VISIBILITY = 1000 # meters; above this, fog has no effect
DELAY_STD_DEV_FRACTION = 0.25   # uncertainty around deterministic delay


@dataclass
class RiskResult:
    miss_probability: float          # 0–100
    projected_delay_mins: float
    p50_delay_mins: float
    p90_delay_mins: float
    histogram: list[int]
    risk_level: RiskLevel
    confidence: float                # 0–1
    deterministic_delay_mins: float
    transfer_buffer_effective_mins: float
    trials: int

    def to_dict(self) -> dict:
        return asdict(self)


def _fog_speed_penalty(fog_visibility_meters: float) -> float:
    """
    Returns a multiplicative slowdown factor in [1.0, 1.0 + FOG_SLOWDOWN_FACTOR].
    1.0 = no slowdown, 1.35 = 35% slower.
    Smooth ramp: visibility 0m -> max penalty; >= reference -> none.
    """
    if fog_visibility_meters >= FOG_REFERENCE_VISIBILITY:
        return 1.0
    if fog_visibility_meters <= 0:
        return 1.0 + FOG_SLOWDOWN_FACTOR
    # linear ramp
    ratio = 1.0 - (fog_visibility_meters / FOG_REFERENCE_VISIBILITY)
    return 1.0 + FOG_SLOWDOWN_FACTOR * ratio


def _accessibility_penalty(accessibility: str | None) -> float:
    """
    Extra minutes required to transfer for passengers needing assistance.
    """
    if not accessibility:
        return 0.0
    acc = accessibility.lower().strip()
    table = {
        "none": 0.0,
        "standard": 0.0,
        "wheelchair": 8.0,
        "mobility": 8.0,
        "visual": 5.0,
        "hearing": 3.0,
        "elderly": 5.0,
        "assisted": 6.0,
    }
    return table.get(acc, 3.0)  # unknown accessibility need -> conservative 3 min


def _station_penalty(station_complexity: str | None) -> float:
    """
    Extra minutes for navigating large/complex junctions.
    """
    if not station_complexity:
        return 2.0
    table = {
        "small": 1.0,
        "medium": 2.0,
        "large": 4.0,
        "mega": 6.0,
        "hub": 6.0,
    }
    return table.get(station_complexity.lower(), 2.0)


def _deterministic_delay(
    leg1_delay_mins: float,
    fog_visibility_meters: float,
    remaining_distance_km: float,
    remaining_time_mins: float,
) -> float:
    """
    Deterministic projected arrival delay:
      leg1_delay + fog-induced slowdown on remaining leg.
    """
    if remaining_time_mins <= 0:
        return max(0.0, leg1_delay_mins)

    # implied speed (km/min) assuming nominal remaining_time
    if remaining_distance_km > 0:
        nominal_speed = remaining_distance_km / remaining_time_mins
    else:
        nominal_speed = 1.0  # fallback

    slowdown = _fog_speed_penalty(fog_visibility_meters)
    # effective speed reduced -> time increases proportionally
    fog_extra_time = remaining_time_mins * (slowdown - 1.0)

    # small deterministic buffer for dwell/boarding
    dwell_extra = 0.0
    return max(0.0, leg1_delay_mins + fog_extra_time + dwell_extra)


def _risk_level_from_probability(p: float) -> RiskLevel:
    if p < 15:
        return "low"
    if p < 40:
        return "moderate"
    if p < 70:
        return "high"
    return "critical"


def _confidence_from_spread(std_dev: float, mean: float) -> float:
    """
    Higher confidence when Monte Carlo spread is small relative to mean delay.
    Returns value in [0.5, 0.99].
    """
    if mean <= 0.01:
        return 0.99
    cv = std_dev / mean  # coefficient of variation
    # cv=0 -> 0.99, cv>=1 -> 0.5
    conf = 0.99 - 0.49 * min(1.0, cv)
    return round(max(0.5, conf), 3)


def _percentile(samples: list[float], percentile: float) -> float:
    ordered = sorted(samples)
    position = (len(ordered) - 1) * percentile
    lower = math.floor(position)
    upper = math.ceil(position)
    fraction = position - lower
    return ordered[lower] * (1.0 - fraction) + ordered[upper] * fraction


def _histogram(samples: list[float], bins: int = 10) -> list[int]:
    counts = [0] * bins
    minimum = min(samples)
    maximum = max(samples)
    if minimum == maximum:
        counts[0] = len(samples)
        return counts

    width = (maximum - minimum) / bins
    for sample in samples:
        index = min(bins - 1, int((sample - minimum) / width))
        counts[index] += 1
    return counts


def calculate_miss_risk(
    leg1_delay_mins: float,
    fog_visibility_meters: float,
    remaining_distance_km: float,
    remaining_time_mins: float,
    transfer_buffer_mins: float,
    station_complexity: str | None = None,
    accessibility: str | None = None,
    trials: int = MONTE_CARLO_TRIALS,
    seed: int | None = 42,
) -> RiskResult:
    """
    Estimate probability of missing a transfer.

    Parameters
    ----------
    leg1_delay_mins : delay already accrued on the first leg (minutes)
    fog_visibility_meters : current visibility
    remaining_distance_km : distance left on current leg
    remaining_time_mins : nominal time left on current leg
    transfer_buffer_mins : scheduled buffer between arrival and next departure
    station_complexity : 'small'|'medium'|'large'|'mega' (optional)
    accessibility : passenger accessibility need (optional)
    trials : Monte Carlo sample count (default 500)
    seed : RNG seed for reproducibility (None -> nondeterministic)

    Returns
    -------
    RiskResult
    """
    # Effective buffer after station + accessibility penalties
    effective_buffer = (
        transfer_buffer_mins
        - _station_penalty(station_complexity)
        - _accessibility_penalty(accessibility)
    )
    effective_buffer = max(0.0, effective_buffer)

    det_delay = _deterministic_delay(
        leg1_delay_mins,
        fog_visibility_meters,
        remaining_distance_km,
        remaining_time_mins,
    )

    # Monte Carlo: sample delay around deterministic estimate
    rng = random.Random(seed)
    std = max(1.0, det_delay * DELAY_STD_DEV_FRACTION) if det_delay > 0 else 0.5

    # Use log-normal-ish sampling for positive, right-skewed delays
    misses = 0
    samples: list[float] = []
    for _ in range(trials):
        # Box-Muller for normal, then clamp >= 0
        u1 = rng.random() or 1e-9
        u2 = rng.random()
        z = math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)
        sampled = det_delay + z * std
        if sampled < 0:
            sampled = 0.0
        samples.append(sampled)
        if sampled > effective_buffer:
            misses += 1

    miss_probability = 100.0 * misses / trials

    # projected delay = mean of samples (smooth, not just deterministic)
    projected = sum(samples) / trials

    # sample std for confidence
    if trials > 1:
        mean = projected
        var = sum((s - mean) ** 2 for s in samples) / (trials - 1)
        sample_std = math.sqrt(var)
    else:
        sample_std = std

    confidence = _confidence_from_spread(sample_std, projected)
    risk_level = _risk_level_from_probability(miss_probability)
    p50_delay = _percentile(samples, 0.50)
    p90_delay = _percentile(samples, 0.90)

    return RiskResult(
        miss_probability=round(miss_probability, 2),
        projected_delay_mins=round(projected, 2),
        p50_delay_mins=round(p50_delay, 2),
        p90_delay_mins=round(p90_delay, 2),
        histogram=_histogram(samples),
        risk_level=risk_level,
        confidence=confidence,
        deterministic_delay_mins=round(det_delay, 2),
        transfer_buffer_effective_mins=round(effective_buffer, 2),
        trials=trials,
    )