# Task 03 (Lab Task 20) — Phone Number Alphabetical Validation
# Enters alphabetical characters into the DemoQA mobile number field,
# triggers validation, and verifies that it is rejected.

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

    # Fill required fields so phone validation can be observed clearly
    driver.find_element(By.ID, "firstName").send_keys("Abdul ")
    driver.find_element(By.ID, "lastName").send_keys("Haseeb")
    male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    driver.execute_script("arguments[0].scrollIntoView(true);", male_label)
    male_label.click()

    # Enter alphabetical characters into the mobile number field
    phone_field = driver.find_element(By.ID, "userNumber")
    phone_field.clear()
    phone_field.send_keys("abcdefghij")

    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(3)

    validation_msg = phone_field.get_attribute("validationMessage")
    border_color = phone_field.value_of_css_property("border-color")
    print("Entered phone value:", phone_field.get_attribute("value"))
    print("Validation message:", validation_msg)
    print("Phone field border-color:", border_color)

    assert validation_msg != "", "Expected validation message for alphabetical phone input!"

    screenshot_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task03_phone_validation.png")
    )
    driver.save_screenshot(screenshot_path)
finally:
    driver.quit()
