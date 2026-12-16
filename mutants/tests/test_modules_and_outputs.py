import json
import sqlite3
import sys
import tempfile
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

ROOT = Path(__file__).resolve().parent.parent
FRONTEND_URL = "http://localhost:3000"
DB_PATH = ROOT / "backend" / "fograil_guard.db"

sys.path.insert(0, str(ROOT / "backend"))

REQUIRED_MODULES = [
    ROOT / "backend" / "app.py",
    ROOT / "backend" / "db.py",
    ROOT / "backend" / "risk_engine.py",
    ROOT / "backend" / "recovery_agent.py",
    ROOT / "frontend" / "src" / "types" / "fograil.ts",
    ROOT / "frontend" / "src" / "lib" / "api.ts",
    ROOT / "frontend" / "src" / "components" / "SimulationForm.tsx",
    ROOT / "frontend" / "src" / "components" / "RiskOutlookCard.tsx",
    ROOT / "frontend" / "src" / "components" / "RecoveryAgentCard.tsx",
    ROOT / "frontend" / "src" / "components" / "HistoryDrawerCard.tsx",
    ROOT / "frontend" / "src" / "app" / "page.tsx",
]


def verify_modules_exist_and_import() -> None:
    print("=== 1. MODULE VERIFICATION ===")
    for path in REQUIRED_MODULES:
        assert path.exists(), f"Missing module: {path}"
        assert path.stat().st_size > 20, f"Empty/stub module: {path}"
        print(f"  [OK] {path.relative_to(ROOT)} ({path.stat().st_size} bytes)")

    import app  # noqa: F401
    import db  # noqa: F401
    import recovery_agent  # noqa: F401
    import risk_engine  # noqa: F401

    print("  [OK] All Python backend modules imported cleanly.")


def make_driver() -> webdriver.Chrome:
    profile = tempfile.mkdtemp(prefix="fograil-verify-")
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument(f"--user-data-dir={profile}")
    opts.add_argument("--window-size=1440,900")

    chrome_bin = next(
        Path("/home/codespace/.cache/ms-playwright").glob("**/chrome-linux64/chrome"),
        None,
    )
    if chrome_bin:
        opts.binary_location = str(chrome_bin)

    try:
        from webdriver_manager.chrome import ChromeDriverManager

        return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
    except Exception:
        return webdriver.Chrome(options=opts)


def set_val(driver, el_id: str, val: str) -> None:
    el = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, el_id)))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
    driver.execute_script(
        """
        const el = arguments[0];
        const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
        setter.call(el, String(arguments[1]));
        el.dispatchEvent(new Event('input', { bubbles: true }));
        el.dispatchEvent(new Event('change', { bubbles: true }));
        """,
        el,
        val,
    )


def verify_outputs_in_ui() -> None:
    print("\n=== 2. OUTPUT VERIFICATION (UI + API + SQLITE) ===")
    driver = make_driver()
    wait = WebDriverWait(driver, 15)

    try:
        driver.get(FRONTEND_URL)
        wait.until(EC.presence_of_element_located((By.ID, "junction")))
        wait.until(EC.presence_of_element_located((By.ID, "station-complexity")))
        wait.until(EC.presence_of_element_located((By.ID, "accessibility")))
        print("  [OK] SimulationForm modular controls rendered (#junction, #station-complexity, #accessibility).")

        # Scenario A: Clear weather + generous buffer -> expected LOW risk, 0.0% miss risk, Monitoring
        Select(driver.find_element(By.ID, "junction")).select_by_value("ADI")
        Select(driver.find_element(By.ID, "station-complexity")).select_by_value("small")
        Select(driver.find_element(By.ID, "accessibility")).select_by_value("none")
        set_val(driver, "remaining-distance", "60")
        set_val(driver, "remaining-time", "45")
        set_val(driver, "transfer-buffer", "90")
        set_val(driver, "min-backup-delay", "10")
        set_val(driver, "fog-visibility", "950")
        set_val(driver, "leg1-delay", "5")

        btn = driver.find_element(By.CSS_SELECTOR, "form button[type='submit']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        btn.click()

        wait.until(lambda d: "Awaiting evaluation" not in d.find_element(By.TAG_NAME, "body").text)
        time.sleep(0.4)
        low_body = driver.find_element(By.TAG_NAME, "body").text

        assert "0.0%" in low_body, f"Expected 0.0% miss risk in low-risk scenario, got:\n{low_body}"
        assert "LOW" in low_body.upper(), "Expected LOW risk badge in RiskOutlookCard"
        assert "Monitoring" in low_body, "Expected Monitoring alert state in low-risk scenario"
        print("  [PASS] Low-risk scenario output matches expected: 0.0% miss risk, LOW badge, Monitoring.")

        # Scenario B: Dense fog + wheelchair + tight buffer -> expected CRITICAL / HIGH alert & alternate train
        Select(driver.find_element(By.ID, "junction")).select_by_value("CNB")
        Select(driver.find_element(By.ID, "station-complexity")).select_by_value("mega")
        Select(driver.find_element(By.ID, "accessibility")).select_by_value("wheelchair")
        set_val(driver, "remaining-distance", "210")
        set_val(driver, "remaining-time", "140")
        set_val(driver, "transfer-buffer", "20")
        set_val(driver, "min-backup-delay", "15")
        set_val(driver, "fog-visibility", "80")
        set_val(driver, "leg1-delay", "65")

        btn = driver.find_element(By.CSS_SELECTOR, "form button[type='submit']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        btn.click()

        wait.until(lambda d: "12418" in d.find_element(By.TAG_NAME, "body").text)
        high_body = driver.find_element(By.TAG_NAME, "body").text

        assert "100.0%" in high_body, "Expected 100.0% miss risk in dense fog + wheelchair + tight buffer scenario"
        assert "CRITICAL" in high_body.upper(), "Expected CRITICAL risk level"
        assert "Backup Trains" in high_body and "12418" in high_body, "Expected backup train 12418 in RecoveryAgentCard"
        assert "Saved SQLite Runs" in high_body, "Expected HistoryDrawerCard to render saved SQLite runs"
        print("  [PASS] High-risk scenario output matches expected: 100.0%, CRITICAL, backup train 12418, HistoryDrawerCard visible.")

        with sqlite3.connect(DB_PATH) as conn:
            row = conn.execute(
                """
                SELECT s.id, s.junction, s.miss_probability, s.risk_level, r.id, r.primary_action
                FROM simulation_runs s
                JOIN recovery_plans r ON r.simulation_id = s.id
                ORDER BY s.id DESC LIMIT 1
                """
            ).fetchone()
        assert row is not None, "Expected linked simulation_runs + recovery_plans row in SQLite"
        print(f"  [PASS] Latest linked SQLite row: sim_id={row[0]}, junction={row[1]}, miss={row[2]}%, risk={row[3]}, rec_id={row[4]}, action={row[5]}")

    finally:
        driver.quit()


def main() -> None:
    verify_modules_exist_and_import()
    verify_outputs_in_ui()
    print("\n[ALL PASSED] Modules and expected outputs verified.")


if __name__ == "__main__":
    main()