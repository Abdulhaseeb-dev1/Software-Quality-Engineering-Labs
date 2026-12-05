# Task 02 (Exercise 2 & Lab Task 1) — Explicit Wait with Expected Conditions
# Uses WebDriverWait and expected_conditions to wait for dynamically enabled
# and dynamically visible elements on DemoQA Dynamic Properties.

import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1. Launch Chrome browser (eager mode avoids waiting on slow third-party ads)
options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
driver = webdriver.Chrome(options=options)
driver.maximize_window()

try:
    # 2. Navigate to DemoQA Dynamic Properties page
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    # 3. Wait until the "enableAfter" button is visible and enabled, then click it
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", btn)
    btn.click()
    print("Button clicked after it became clickable:", btn.text)

    # 4. Wait until the color-change element is visible
    elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color change element visible:", elem.text)

    # 5. Wait until the "visibleAfter" button is clickable, then click it
    visible_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    visible_btn.click()
    print("Visible After 5 Seconds button clicked:", visible_btn.text)

    # 6. Save screenshot to Lab-05/Output/screenshots
    screenshot_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task02_explicit_wait.png")
    )
    driver.save_screenshot(screenshot_path)
finally:
    driver.quit()
