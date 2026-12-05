# Task 04 (Lab Task 21) — Account Passcode Verification
# Opens the passcode verification form, enters mismatched passwords,
# submits the form, verifies the error message, and saves a screenshot.

import os
import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    base_path = Path(__file__).resolve() if "__file__" in globals() else Path.cwd() / "script.py"
    form_url = base_path.with_name("password_form.html").resolve().as_uri()
    driver.get(form_url)
    time.sleep(20)

    driver.find_element(By.ID, "memberName").send_keys("Abdul Haseeb")
    driver.find_element(By.ID, "primaryPass").send_keys("Cholocolate")
    driver.find_element(By.ID, "repeatedPass").send_keys("right321")

    driver.find_element(By.ID, "createBtn").click()
    time.sleep(20)

    status_text = driver.find_element(By.ID, "statusBanner").text
    print("Displayed status:", status_text)
    assert "not identical" in status_text.lower(), "Expected password mismatch message!"

    screenshot_path = os.path.abspath(
        os.path.join(base_path.parent, "..", "..", "Output", "screenshots", "task04_password_confirmation.png")
    )
    os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
    driver.save_screenshot(screenshot_path)
    print("Screenshot saved to:", screenshot_path)
finally:
    driver.quit()