# Task 03 (Exercise 5) — Radio Button Selection
# Locates the available gender radio options on DemoQA, selects one,
# verifies its selected state, then selects another and observes that
# only one option in the same group remains selected.

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch Chrome browser (eager mode avoids waiting on slow third-party ads)
options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
driver = webdriver.Chrome(options=options)
driver.maximize_window()

# 2. Navigate to the DemoQA practice form
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# 3. Locate the radio inputs and their clickable labels
male_input = driver.find_element(By.ID, "gender-radio-1")
female_input = driver.find_element(By.ID, "gender-radio-2")
other_input = driver.find_element(By.ID, "gender-radio-3")

male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
female_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']")

driver.execute_script("arguments[0].scrollIntoView(true);", male_label)

# 4. Select Male and verify
male_label.click()
time.sleep(1)
print("After clicking Male:")
print("  Male selected:", male_input.is_selected())
print("  Female selected:", female_input.is_selected())
print("  Other selected:", other_input.is_selected())

# 5. Select Female and verify only Female remains selected
female_label.click()
time.sleep(1)
print("After clicking Female:")
print("  Male selected:", male_input.is_selected())
print("  Female selected:", female_input.is_selected())
print("  Other selected:", other_input.is_selected())

# Save screenshot to Lab-03/Output/screenshots
screenshot_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task03_radio_buttons.png")
)
driver.save_screenshot(screenshot_path)

# 6. Close the browser
driver.quit()
