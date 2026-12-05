# Task 02 (Exercise 2) — Email Format Validation
# Enters invalid email strings and then a valid email (hashir.meraj@example.com),
# reading the browser's validationMessage for each invalid input.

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

    invalid_emails = [
        "invalid@email",
        "wrong@",
        "@notdomain.com",
        "user123@.com",
    ]
    valid_email = "Abdul.Haseeb@example.com"

    email_field = driver.find_element(By.ID, "userEmail")
    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)

    for email in invalid_emails:
        email_field.clear()
        email_field.send_keys(email)
        driver.execute_script("arguments[0].click();", submit_btn)
        time.sleep(2)

        validation_msg = email_field.get_attribute("validationMessage")
        print(f"Email: {email} -> Validation: {validation_msg}")

    # Enter a valid-format email value
    email_field.clear()
    email_field.send_keys(valid_email)
    time.sleep(3)
    print("Valid-format email entered:", email_field.get_attribute("value"))
    print("Validation after valid email:", repr(email_field.get_attribute("validationMessage")))

    screenshot_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task02_email_validation.png")
    )
    driver.save_screenshot(screenshot_path)
finally:
    driver.quit()
