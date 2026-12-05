# Task 03 (Exercise 3) — Prompt Dialog
# Opens DemoQA Alerts page, triggers a prompt dialog, enters "Hashir Meraj",
# accepts it, and verifies the response text on the page.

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

    # 3. Trigger the prompt dialog (note DemoQA uses id "promtButton")
    prompt_btn = driver.find_element(By.ID, "promtButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", prompt_btn)
    prompt_btn.click()

    # 4. Wait for the prompt, pause to view it, enter name, and accept
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    time.sleep(2)
    print("Prompt message:", prompt.text)

    prompt.send_keys("Abdul Haseeb")
    time.sleep(1)
    prompt.accept()
    time.sleep(1)

    # 5. Read and verify the response displayed on the webpage
    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)
    assert "Abdul Haseeb" in result.text, "Name did not appear in prompt response!"
finally:
    driver.quit()
