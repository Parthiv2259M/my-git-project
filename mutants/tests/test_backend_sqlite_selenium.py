import sqlite3
import tempfile
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

FRONTEND_URL = "http://localhost:3000"
DB_PATH = Path(__file__).resolve().parent.parent / "backend" / "fograil_guard.db"


def build_chrome_driver() -> webdriver.Chrome:
    user_data = tempfile.mkdtemp(prefix="fograil-sel-")
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument(f"--user-data-dir={user_data}")
    options.add_argument("--window-size=1440,900")

    playwright_chrome = next(
        Path("/home/codespace/.cache/ms-playwright").glob("**/chrome-linux64/chrome"),
        None,
    )
    if playwright_chrome:
        options.binary_location = str(playwright_chrome)

    try:
        from webdriver_manager.chrome import ChromeDriverManager

        service = Service(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)
    except Exception:
        return webdriver.Chrome(options=options)


def set_input_value(driver, element_id: str, value: str) -> None:
    el = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, element_id)))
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
        value,
    )


def main() -> None:
    assert DB_PATH.exists(), f"SQLite DB not found at {DB_PATH}. Start FastAPI backend first."

    with sqlite3.connect(DB_PATH) as conn:
        before_sims = conn.execute("SELECT COUNT(*) FROM simulation_runs").fetchone()[0]
        before_recs = conn.execute("SELECT COUNT(*) FROM recovery_plans").fetchone()[0]

    driver = build_chrome_driver()
    wait = WebDriverWait(driver, 15)

    try:
        driver.get(FRONTEND_URL)
        wait.until(EC.presence_of_element_located((By.ID, "simulate-btn")) if False else EC.presence_of_element_located((By.TAG_NAME, "form")))

        Select(driver.find_element(By.ID, "junction")).select_by_value("PRYJ")
        Select(driver.find_element(By.ID, "station-complexity")).select_by_value("large")
        Select(driver.find_element(By.ID, "accessibility")).select_by_value("elderly")

        set_input_value(driver, "remaining-distance", "165")
        set_input_value(driver, "remaining-time", "110")
        set_input_value(driver, "transfer-buffer", "25")
        set_input_value(driver, "min-backup-delay", "15")
        set_input_value(driver, "fog-visibility", "110")
        set_input_value(driver, "leg1-delay", "55")

        submit_btn = driver.find_element(By.CSS_SELECTOR, "form button[type='submit']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        submit_btn.click()

        wait.until(lambda d: "Awaiting evaluation" not in d.find_element(By.TAG_NAME, "body").text)
        time.sleep(0.5)

        body_text = driver.find_element(By.TAG_NAME, "body").text
        assert "%" in body_text, "Expected miss probability % in UI output"
        assert "Backup Trains" in body_text, "Expected Backup Trains section in UI output"

        with sqlite3.connect(DB_PATH) as conn:
            after_sims = conn.execute("SELECT COUNT(*) FROM simulation_runs").fetchone()[0]
            after_recs = conn.execute("SELECT COUNT(*) FROM recovery_plans").fetchone()[0]
            latest_sim = conn.execute(
                """
                SELECT id, junction, miss_probability, risk_level, created_at
                FROM simulation_runs
                ORDER BY id DESC LIMIT 1
                """
            ).fetchone()
            latest_rec = conn.execute(
                """
                SELECT id, simulation_id, junction, primary_action
                FROM recovery_plans
                ORDER BY id DESC LIMIT 1
                """
            ).fetchone()

        assert after_sims > before_sims, f"Expected simulation_runs to increase ({before_sims} -> {after_sims})"
        assert after_recs > before_recs, f"Expected recovery_plans to increase ({before_recs} -> {after_recs})"

        print("[PASS] Backend evaluated simulation & recovery plan.")
        print(f"[PASS] SQLite simulation_runs: {before_sims} -> {after_sims} | Latest: {latest_sim}")
        print(f"[PASS] SQLite recovery_plans: {before_recs} -> {after_recs} | Latest: {latest_rec}")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()