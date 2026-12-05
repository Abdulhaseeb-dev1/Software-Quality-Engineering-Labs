# Task 01 (Exercise 1) — Simple Alert (accept / dismiss)
# Opens DemoQA Alerts page, triggers the simple alert, reads its message,
# and accepts it.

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

    # 3. Trigger the simple JavaScript alert
    alert_btn = driver.find_element(By.ID, "alertButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", alert_btn)
    alert_btn.click()

    # 4. Wait until the alert exists, then switch to it
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    time.sleep(2)

    print("Alert text:", alert.text)
    alert.accept()  # Click OK
    print("Alert accepted.")
finally:
    driver.quit()
