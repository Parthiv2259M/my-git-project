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


def make_driver() -> webdriver.Chrome:
    profile = tempfile.mkdtemp(prefix="fograil-multi-")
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


def run_scenario(driver, wait, cfg: dict[str, str]) -> str:
    Select(driver.find_element(By.ID, "junction")).select_by_value(cfg["junction"])
    Select(driver.find_element(By.ID, "station-complexity")).select_by_value(cfg["complexity"])
    Select(driver.find_element(By.ID, "accessibility")).select_by_value(cfg["accessibility"])
    set_val(driver, "remaining-distance", cfg["distance"])
    set_val(driver, "remaining-time", cfg["time"])
    set_val(driver, "transfer-buffer", cfg["buffer"])
    set_val(driver, "min-backup-delay", cfg["backup_delay"])
    set_val(driver, "fog-visibility", cfg["visibility"])
    set_val(driver, "leg1-delay", cfg["delay"])

    btn = driver.find_element(By.CSS_SELECTOR, "form button[type='submit']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
    btn.click()

    wait.until(lambda d: "Awaiting evaluation" not in d.find_element(By.TAG_NAME, "body").text)
    time.sleep(0.4)
    return driver.find_element(By.TAG_NAME, "body").text


def main() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        start_sims = conn.execute("SELECT COUNT(*) FROM simulation_runs").fetchone()[0]

    driver = make_driver()
    wait = WebDriverWait(driver, 15)

    try:
        driver.get(FRONTEND_URL)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "form")))

        low_text = run_scenario(
            driver,
            wait,
            {
                "junction": "ADI",
                "complexity": "small",
                "accessibility": "none",
                "distance": "60",
                "time": "45",
                "buffer": "90",
                "backup_delay": "10",
                "visibility": "950",
                "delay": "5",
            },
        )
        assert "Monitoring" in low_text or "low" in low_text.lower()

        high_text = run_scenario(
            driver,
            wait,
            {
                "junction": "CNB",
                "complexity": "mega",
                "accessibility": "wheelchair",
                "distance": "210",
                "time": "140",
                "buffer": "20",
                "backup_delay": "15",
                "visibility": "80",
                "delay": "65",
            },
        )
        assert "Backup Trains" in high_text and "12418" in high_text

        with sqlite3.connect(DB_PATH) as conn:
            end_sims = conn.execute("SELECT COUNT(*) FROM simulation_runs").fetchone()[0]

        assert end_sims >= start_sims + 2, f"Expected >=2 new simulations in SQLite ({start_sims} -> {end_sims})"
        print(f"[PASS] Multi-scenario Selenium + SQLite verified ({start_sims} -> {end_sims} runs).")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()