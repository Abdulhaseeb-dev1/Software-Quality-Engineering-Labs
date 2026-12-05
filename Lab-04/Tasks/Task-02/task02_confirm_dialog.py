# Task 02 (Exercise 2) — Confirm Dialog
# Opens DemoQA Alerts page, triggers a confirm dialog, dismisses it (Cancel),
# and reads and prints the result shown on the page.

import time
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
    # 2. Navigate to DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")
    time.sleep(2)

    # 3. Trigger the confirm dialog
    confirm_btn = driver.find_element(By.ID, "confirmButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
    confirm_btn.click()

    # 4. Wait for the dialog, switch to it, pause to view it, and dismiss (Cancel)
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    time.sleep(2)

    print("Confirm text:", confirm.text)
    confirm.dismiss()  # Click Cancel
    time.sleep(1)

    # 5. Read and print the result text on the page
    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)
finally:
    driver.quit()
