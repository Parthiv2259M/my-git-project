from backend.recovery_agent import build_recovery_plan
from backend.risk_engine import calculate_miss_risk


def test_fog_slowdown_and_distance_scaling() -> None:
    clear = calculate_miss_risk(
        leg1_delay_mins=5, fog_visibility_meters=1000,
        remaining_distance_km=80, remaining_time_mins=60,
        transfer_buffer_mins=60, station_complexity="small",
        accessibility="none", trials=200, seed=42,
    )
    dense = calculate_miss_risk(
        leg1_delay_mins=0, fog_visibility_meters=60,
        remaining_distance_km=180, remaining_time_mins=140,
        transfer_buffer_mins=45, station_complexity="small",
        accessibility="none", trials=300, seed=42,
    )
    short_fog = calculate_miss_risk(
        leg1_delay_mins=0, fog_visibility_meters=120,
        remaining_distance_km=10, remaining_time_mins=180,
        transfer_buffer_mins=60, station_complexity="small",
        accessibility="none", trials=300, seed=42,
    )
    long_fog = calculate_miss_risk(
        leg1_delay_mins=0, fog_visibility_meters=120,
        remaining_distance_km=400, remaining_time_mins=180,
        transfer_buffer_mins=60, station_complexity="small",
        accessibility="none", trials=300, seed=42,
    )
    assert abs(clear.fog_slowdown_factor - 1.0) < 1e-6
    assert dense.fog_slowdown_factor > 1.30
    assert long_fog.deterministic_delay_mins > short_fog.deterministic_delay_mins
    assert long_fog.p50_delay_mins > short_fog.p50_delay_mins


def test_thresholds_alerts_and_buffers() -> None:
    zero_risk = calculate_miss_risk(
        leg1_delay_mins=0, fog_visibility_meters=1000,
        remaining_distance_km=60, remaining_time_mins=45,
        transfer_buffer_mins=120, station_complexity="small",
        accessibility="none", trials=200, seed=42,
    )
    borderline = calculate_miss_risk(
        leg1_delay_mins=30, fog_visibility_meters=350,
        remaining_distance_km=110, remaining_time_mins=95,
        transfer_buffer_mins=40, station_complexity="medium",
        accessibility="none", trials=500, seed=42,
    )
    floored = calculate_miss_risk(
        leg1_delay_mins=0, fog_visibility_meters=1000,
        transfer_buffer_mins=10, station_complexity="mega",
        accessibility="wheelchair", trials=100, seed=42,
    )
    no_acc = calculate_miss_risk(
        leg1_delay_mins=35, fog_visibility_meters=180,
        transfer_buffer_mins=45, station_complexity="large",
        accessibility="none", trials=100, seed=42,
    )
    wc_acc = calculate_miss_risk(
        leg1_delay_mins=35, fog_visibility_meters=180,
        transfer_buffer_mins=45, station_complexity="large",
        accessibility="wheelchair", trials=100, seed=42,
    )
    assert zero_risk.should_alert is False
    assert borderline.should_alert is True
    if borderline.miss_probability >= 70.0:
        assert borderline.risk_level == "critical"
    assert floored.transfer_buffer_effective_mins == 1.0
    assert wc_acc.transfer_buffer_effective_mins < no_acc.transfer_buffer_effective_mins


def test_recovery_agent_actions() -> None:
    low_plan = build_recovery_plan(junction="ADI", accessibility="none", miss_probability=5.0, risk_level="low")
    high_plan = build_recovery_plan(junction="CNB", accessibility="wheelchair", miss_probability=85.0, risk_level="critical")
    assert low_plan.primary_action == "proceed"
    assert high_plan.primary_action == "prepare_alternate"
    assert len(high_plan.backup_trains) >= 2
