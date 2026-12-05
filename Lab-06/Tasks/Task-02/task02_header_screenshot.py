# Task 02 (Exercise 2 & Lab Task 2) — Element / Header Screenshot
# Opens Wikipedia and captures a screenshot of only the header/logo section.

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.wikipedia.org")
    time.sleep(2)

    # Locate the header/logo section on Wikipedia
    header = driver.find_element(By.CSS_SELECTOR, ".central-textlogo")

    screenshot_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task02_header_screenshot.png")
    )
    header.screenshot(screenshot_path)
    print("Header element screenshot saved -> task02_header_screenshot.png")
finally:
    driver.quit()
