# Task 03 (Lab Task 2) — Compare Implicit Wait vs Explicit Wait
# Times how long implicit wait and explicit wait each take to locate and
# interact with dynamic elements (in separate sessions, without mixing waits).

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/dynamic-properties"


def test_implicit_wait():
    options = webdriver.ChromeOptions()
    options.page_load_strategy = "eager"
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    try:
        driver.implicitly_wait(10)
        driver.get(URL)

        start = time.time()
        btn = driver.find_element(By.ID, "visibleAfter")
        elapsed = time.time() - start
        print(f"Implicit Wait found '{btn.text}' in {elapsed:.2f}s")
        return elapsed
    finally:
        driver.quit()


def test_explicit_wait():
    options = webdriver.ChromeOptions()
    options.page_load_strategy = "eager"
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    try:
        driver.get(URL)
        wait = WebDriverWait(driver, 15)

        start = time.time()
        btn = wait.until(EC.element_to_be_clickable((By.ID, "visibleAfter")))
        elapsed = time.time() - start
        print(f"Explicit Wait found clickable '{btn.text}' in {elapsed:.2f}s")

        screenshot_path = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task03_wait_comparison.png")
        )
        driver.save_screenshot(screenshot_path)
        return elapsed
    finally:
        driver.quit()


implicit_time = test_implicit_wait()
explicit_time = test_explicit_wait()

print("\nComparison Summary:")
print(f"  Implicit Wait time: {implicit_time:.2f}s (only checks DOM presence)")
print(f"  Explicit Wait time: {explicit_time:.2f}s (waits for exact condition like clickability)")
