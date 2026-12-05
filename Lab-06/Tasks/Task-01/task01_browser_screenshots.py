# Task 01 (Exercise 1 & Lab Task 1) — Browser Screenshots
# Navigates to 3 different websites, saves a screenshot for each,
# and prints Base64 / PNG byte sizes for the first page.

import os
import time
from selenium import webdriver

websites = [
    ("https://www.wikipedia.org", "task01_wikipedia.png"),
    ("https://example.com", "task01_example.png"),
    ("https://the-internet.herokuapp.com", "task01_the_internet.png"),
]

screenshots_dir = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots")
)

driver = webdriver.Chrome()
driver.maximize_window()

try:
    for url, filename in websites:
        driver.get(url)
        time.sleep(2)

        filepath = os.path.join(screenshots_dir, filename)
        driver.save_screenshot(filepath)
        print(f"Saved screenshot for {url} -> {filename}")

        if filename == "task01_wikipedia.png":
            screenshot_b64 = driver.get_screenshot_as_base64()
            screenshot_bytes = driver.get_screenshot_as_png()
            print("Base64 characters:", len(screenshot_b64))
            print("PNG bytes:", len(screenshot_bytes))
finally:
    driver.quit()
