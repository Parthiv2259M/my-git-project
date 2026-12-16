import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))

from recovery_agent import build_recovery_plan
from risk_engine import calculate_miss_risk


def main() -> None:
    clear_day = calculate_miss_risk(
        leg1_delay_mins=5,
        fog_visibility_meters=1000,
        remaining_distance_km=80,
        remaining_time_mins=60,
        transfer_buffer_mins=60,
        station_complexity="small",
        accessibility="none",
    )
    dense_fog_tight = calculate_miss_risk(
        leg1_delay_mins=65,
        fog_visibility_meters=60,
        remaining_distance_km=220,
        remaining_time_mins=150,
        transfer_buffer_mins=25,
        station_complexity="mega",
        accessibility="wheelchair",
    )
    no_access = calculate_miss_risk(
        leg1_delay_mins=35,
        fog_visibility_meters=180,
        transfer_buffer_mins=45,
        station_complexity="large",
        accessibility="none",
    )
    wheelchair_access = calculate_miss_risk(
        leg1_delay_mins=35,
        fog_visibility_meters=180,
        transfer_buffer_mins=45,
        station_complexity="large",
        accessibility="wheelchair",
    )

    assert clear_day.miss_probability <= dense_fog_tight.miss_probability, (
        "Dense fog with tight buffer must not have lower miss probability than clear day"
    )
    assert clear_day.fog_slowdown_factor == 1.0, "Clear 1000m visibility should have 1.0x slowdown"
    assert dense_fog_tight.fog_slowdown_factor > 1.25, "Dense 60m fog should have strong slowdown"
    assert wheelchair_access.transfer_buffer_effective_mins < no_access.transfer_buffer_effective_mins, (
        "Wheelchair accessibility should reduce effective transfer buffer"
    )

    plan = build_recovery_plan(
        junction="CNB",
        accessibility="wheelchair",
        miss_probability=dense_fog_tight.miss_probability,
        risk_level=dense_fog_tight.risk_level,
        min_departure_delay=20,
    )
    assert len(plan.backup_trains) >= 2
    assert "wheelchair" in plan.transfer_guide["guidance"].lower() or "buggy" in plan.transfer_guide["guidance"].lower()

    print("=== INPUT ANALYSIS SUMMARY ===")
    for name, res in [
        ("Clear / Generous Buffer", clear_day),
        ("Dense Fog / Mega / Wheelchair", dense_fog_tight),
        ("Moderate Fog / None", no_access),
        ("Moderate Fog / Wheelchair", wheelchair_access),
    ]:
        print(
            f"{name:32s} | miss={res.miss_probability:5.1f}% | risk={res.risk_level:8s} | "
            f"eff_buf={res.transfer_buffer_effective_mins:4.1f}m | p90={res.p90_delay_mins:5.1f}m | "
            f"slack={res.slack_margin_mins:6.1f}m | slow={res.fog_slowdown_factor:.3f}x"
        )
    print("[PASS] All input sensitivity & accessibility assertions passed.")


if __name__ == "__main__":
    main()