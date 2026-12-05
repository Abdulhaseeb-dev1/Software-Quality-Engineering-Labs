# Task 03 (Exercise 3 & Lab Task 3) — Timestamped Screenshot on Test Failure
# Uses unittest to automatically save a timestamped screenshot whenever a test fails.

import os
import time
import unittest
from datetime import datetime
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def save_failure_screenshot(self, test_name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"task03_failure_{test_name}_{timestamp}.png"
        filepath = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", filename)
        )
        self.driver.save_screenshot(filepath)
        print(f"Failure screenshot saved -> {filename}")

    def test_example_title_passes(self):
        try:
            self.driver.get("https://example.com")
            time.sleep(5)
            assert "Example Domain" in self.driver.title
        except AssertionError:
            self.save_failure_screenshot("test_example_title_passes")
            raise

    def test_wikipedia_wrong_title_fails(self):
        try:
            self.driver.get("https://www.wikipedia.org")
            time.sleep(5)
            # Intentional wrong assertion to demonstrate failure screenshot
            assert "Not Wikipedia" in self.driver.title
        except AssertionError:
            self.save_failure_screenshot("test_wikipedia_wrong_title_fails")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
