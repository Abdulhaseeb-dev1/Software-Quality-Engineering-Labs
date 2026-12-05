# Task 01 (Exercise 1 & Lab Task 19) — Required Field Validation
# Opens DemoQA practice form, submits with all required fields empty,
# inspects CSS border-color and native validationMessage, and saves a screenshot.

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
driver = webdriver.Chrome(options=options)
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    time.sleep(2)

    # Attempt to submit without filling required fields
    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(3)

    # Inspect required fields' border-color and browser validationMessage
    for field_id in ["firstName", "lastName", "userNumber"]:
        field = driver.find_element(By.ID, field_id)
        border_color = field.value_of_css_property("border-color")
        validation_msg = field.get_attribute("validationMessage")
        print(f"{field_id} -> border-color: {border_color} | validationMessage: {validation_msg}")

    screenshot_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task01_required_fields.png")
    )
    driver.save_screenshot(screenshot_path)
finally:
    driver.quit()
