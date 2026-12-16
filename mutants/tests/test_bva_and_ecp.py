import sys
from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))

from app import app
from recovery_agent import build_recovery_plan
from risk_engine import calculate_miss_risk


def test_bva_boundaries() -> None:
    # 1. Fog visibility boundaries: 0m (zero vis), 1000m (clear threshold), >1000m clamped slowdown
    vis_zero = calculate_miss_risk(leg1_delay_mins=0, fog_visibility_meters=0, transfer_buffer_mins=50)
    vis_1000 = calculate_miss_risk(leg1_delay_mins=0, fog_visibility_meters=1000, transfer_buffer_mins=50)
    vis_over = calculate_miss_risk(leg1_delay_mins=0, fog_visibility_meters=2500, transfer_buffer_mins=50)

    assert vis_zero.fog_slowdown_factor == 1.45
    assert vis_1000.fog_slowdown_factor == 1.0
    assert vis_over.fog_slowdown_factor == 1.0

    # 2. Effective transfer buffer floor at 1.0m (e.g., buffer=10, mega=25, wheelchair=15 -> max(1.0, -30) = 1.0)
    floored = calculate_miss_risk(
        leg1_delay_mins=0,
        fog_visibility_meters=1000,
        transfer_buffer_mins=10,
        station_complexity="mega",
        accessibility="wheelchair",
    )
    assert floored.transfer_buffer_effective_mins == 1.0

    # 3. Minimum trials boundary (50 trials)
    min_trials = calculate_miss_risk(leg1_delay_mins=20, fog_visibility_meters=300, trials=50)
    assert min_trials.trials == 50

    print("[PASS] BVA boundary tests passed.")


def test_ecp_partitions_and_invalid_inputs() -> None:
    # Valid partitions across station complexity & accessibility
    for comp in ["small", "medium", "large", "mega", "unknown_fallback"]:
        for acc in ["none", "elderly", "luggage_heavy", "wheelchair", "unknown_fallback"]:
            res = calculate_miss_risk(
                leg1_delay_mins=25,
                fog_visibility_meters=250,
                station_complexity=comp,
                accessibility=acc,
                trials=100,
            )
            assert res.risk_level in {"low", "moderate", "high", "critical"}
            assert 0.0 <= res.miss_probability <= 100.0
            assert 0.35 <= res.confidence <= 0.98

    # Recovery agent action partitions: low risk -> proceed, critical risk -> prepare_alternate
    low_plan = build_recovery_plan(junction="ADI", accessibility="none", miss_probability=5.0, risk_level="low")
    high_plan = build_recovery_plan(junction="CNB", accessibility="wheelchair", miss_probability=85.0, risk_level="critical")
    assert low_plan.primary_action == "proceed"
    assert high_plan.primary_action == "prepare_alternate"

    # Invalid API partitions (out-of-range numeric fields -> HTTP 422)
    with TestClient(app) as client:
        bad_neg_delay = client.post("/api/evaluate", json={"leg1_delay_mins": -1})
        bad_too_many_trials = client.post("/api/evaluate", json={"trials": 10000})
        bad_low_trials = client.post("/api/evaluate", json={"trials": 10})
        assert bad_neg_delay.status_code == 422
        assert bad_too_many_trials.status_code == 422
        assert bad_low_trials.status_code == 422

    print("[PASS] ECP valid, fallback, and invalid (422) partition tests passed.")


def main() -> None:
    test_bva_boundaries()
    test_ecp_partitions_and_invalid_inputs()
    print("\n[ALL PASSED] BVA & ECP test suite succeeded.")


if __name__ == "__main__":
    main()