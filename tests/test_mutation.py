import ast
import importlib.util
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from recovery_agent import build_recovery_plan
from risk_engine import calculate_miss_risk


def check_suite_on_module(risk_fn, rec_fn) -> bool:
    """Returns True if assertions pass (mutant survived), False if caught (killed)."""
    try:
        clear = risk_fn(
            leg1_delay_mins=5,
            fog_visibility_meters=1000,
            remaining_distance_km=80,
            remaining_time_mins=60,
            transfer_buffer_mins=60,
            station_complexity="small",
            accessibility="none",
            trials=200,
            seed=42,
        )
        zero_risk = risk_fn(
            leg1_delay_mins=0,
            fog_visibility_meters=1000,
            remaining_distance_km=60,
            remaining_time_mins=45,
            transfer_buffer_mins=120,
            station_complexity="small",
            accessibility="none",
            trials=200,
            seed=42,
        )
        dense_low_base = risk_fn(
            leg1_delay_mins=0,
            fog_visibility_meters=60,
            remaining_distance_km=180,
            remaining_time_mins=140,
            transfer_buffer_mins=45,
            station_complexity="small",
            accessibility="none",
            trials=300,
            seed=42,
        )
        short_fog = risk_fn(
            leg1_delay_mins=0,
            fog_visibility_meters=120,
            remaining_distance_km=10,
            remaining_time_mins=180,
            transfer_buffer_mins=60,
            station_complexity="small",
            accessibility="none",
            trials=300,
            seed=42,
        )
        long_fog = risk_fn(
            leg1_delay_mins=0,
            fog_visibility_meters=120,
            remaining_distance_km=400,
            remaining_time_mins=180,
            transfer_buffer_mins=60,
            station_complexity="small",
            accessibility="none",
            trials=300,
            seed=42,
        )
        borderline = risk_fn(
            leg1_delay_mins=30,
            fog_visibility_meters=350,
            remaining_distance_km=110,
            remaining_time_mins=95,
            transfer_buffer_mins=40,
            station_complexity="medium",
            accessibility="none",
            trials=500,
            seed=42,
        )
        floored = risk_fn(
            leg1_delay_mins=0,
            fog_visibility_meters=1000,
            transfer_buffer_mins=10,
            station_complexity="mega",
            accessibility="wheelchair",
            trials=100,
            seed=42,
        )
        no_acc = risk_fn(
            leg1_delay_mins=35,
            fog_visibility_meters=180,
            transfer_buffer_mins=45,
            station_complexity="large",
            accessibility="none",
            trials=100,
            seed=42,
        )
        wc_acc = risk_fn(
            leg1_delay_mins=35,
            fog_visibility_meters=180,
            transfer_buffer_mins=45,
            station_complexity="large",
            accessibility="wheelchair",
            trials=100,
            seed=42,
        )

        assert abs(clear.fog_slowdown_factor - 1.0) < 1e-6
        assert zero_risk.should_alert is False
        assert dense_low_base.fog_slowdown_factor > 1.30
        assert long_fog.deterministic_delay_mins > short_fog.deterministic_delay_mins
        assert long_fog.p50_delay_mins > short_fog.p50_delay_mins
        assert borderline.should_alert is True
        if borderline.miss_probability >= 70.0:
            assert borderline.risk_level == "critical"

        assert floored.transfer_buffer_effective_mins == 1.0
        assert wc_acc.transfer_buffer_effective_mins < no_acc.transfer_buffer_effective_mins

        low_plan = rec_fn(junction="ADI", accessibility="none", miss_probability=5.0, risk_level="low")
        high_plan = rec_fn(junction="CNB", accessibility="wheelchair", miss_probability=85.0, risk_level="critical")
        assert low_plan.primary_action == "proceed"
        assert high_plan.primary_action == "prepare_alternate"
        assert len(high_plan.backup_trains) >= 2
        return True
    except AssertionError:
        return False


def load_mutated_engine(line_no: int, target_val: float, replacement_val: float):
    src = (BACKEND_DIR / "risk_engine.py").read_text(encoding="utf-8")
    tree = ast.parse(src)

    mutated = False
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Constant)
            and getattr(node, "lineno", None) == line_no
            and isinstance(node.value, (int, float))
            and not isinstance(node.value, bool)
            and float(node.value) == float(target_val)
        ):
            node.value = replacement_val
            mutated = True
            break

    if not mutated:
        return None

    ast.fix_missing_locations(tree)
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tmp:
        tmp.write(ast.unparse(tree))
        tmp_path = Path(tmp.name)

    mod_name = f"mut_risk_{line_no}_{tmp_path.stem}"
    spec = importlib.util.spec_from_file_location(mod_name, tmp_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    sys.modules[mod_name] = mod
    try:
        spec.loader.exec_module(mod)
    finally:
        tmp_path.unlink(missing_ok=True)
    return mod.calculate_miss_risk


MUTATIONS = [
    (47, 0.45, 0.0, "fog slowdown factor 0.45 -> 0.0"),
    (112, 0.35, 0.0, "distance factor cap 0.35 -> 0.0"),
    (144, 70.0, 99.5, "critical threshold 70.0 -> 99.5"),
    (150, 40.0, 0.0, "alert threshold 40.0 -> 0.0"),
]


def test_all_engine_mutants_killed() -> None:
    assert check_suite_on_module(calculate_miss_risk, build_recovery_plan), "Baseline suite failed!"
    for line_no, target, repl, desc in MUTATIONS:
        mut_fn = load_mutated_engine(line_no, target, repl)
        if mut_fn is not None:
            survived = check_suite_on_module(mut_fn, build_recovery_plan)
            assert not survived, f"Mutant survived: {desc}"


def main() -> None:
    assert check_suite_on_module(calculate_miss_risk, build_recovery_plan), "Baseline suite failed!"
    killed = 0
    tested = 0
    for line_no, target, repl, desc in MUTATIONS:
        mut_fn = load_mutated_engine(line_no, target, repl)
        if mut_fn is None:
            print(f"[SKIP] Line {line_no} constant {target} not found ({desc})")
            continue
        tested += 1
        survived = check_suite_on_module(mut_fn, build_recovery_plan)
        if not survived:
            killed += 1
            print(f"[KILLED] {desc}")
        else:
            print(f"[SURVIVED] {desc}")
    score = (killed / tested * 100.0) if tested else 0.0
    print(f"\nMutation Score: {killed}/{tested} killed ({score:.1f}%)")


if __name__ == "__main__":
    main()
