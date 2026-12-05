# Task 01 (Exercise 1) — Implicit Wait
# Applies a global 10-second implicit wait and locates a dynamic element
# on DemoQA Dynamic Properties.

import os
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch Chrome browser (eager mode avoids waiting on slow third-party ads)
options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
driver = webdriver.Chrome(options=options)
driver.maximize_window()

try:
    # 2. Apply a 10-second implicit wait globally
    driver.implicitly_wait(10)

    # 3. Navigate to DemoQA Dynamic Properties page
    driver.get("https://demoqa.com/dynamic-properties")

    # 4. Locate the button (and wait for the 5-second visible button with implicit wait)
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text (enableAfter):", btn.text)

    visible_btn = driver.find_element(By.ID, "visibleAfter")
    print("Button text (visibleAfter):", visible_btn.text)

    # 5. Save screenshot to Lab-05/Output/screenshots
    screenshot_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task01_implicit_wait.png")
    )
    driver.save_screenshot(screenshot_path)
finally:
    driver.quit()
