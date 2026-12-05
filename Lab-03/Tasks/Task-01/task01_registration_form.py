import os
import time
from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# 1. Launch Chrome browser
options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
driver = webdriver.Chrome(options=options)
driver.maximize_window()

wait = WebDriverWait(driver, 15)

try:
    # 2. Navigate to the DemoQA practice form
    driver.get("https://demoqa.com/automation-practice-form")
    first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
    time.sleep(5)

    # Optional: remove fixed/sticky ads that can block clicks on DemoQA
    driver.execute_script("""
        document.querySelectorAll('footer, [id*="ad"], [class*="ad"]').forEach(el => {
            if (getComputedStyle(el).position === 'fixed') el.style.display = 'none';
        });
    """)

    # 3. Locate and fill first name, last name, and email
    first_name.clear()
    first_name.send_keys("Abdul")

    last_name = driver.find_element(By.ID, "lastName")
    last_name.clear()
    last_name.send_keys("Haseeb")

    email = driver.find_element(By.ID, "userEmail")
    email.clear()
    email.send_keys("Abdul.haseeb@example.com")

    # 4. Select a gender option (scroll to center, then click label)
    male_label = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='gender-radio-1']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", male_label)
    try:
        male_label.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", male_label)

    # 5. Enter 10-digit mobile number (DemoQA expects 10 digits)
    mobile = driver.find_element(By.ID, "userNumber")
    mobile.clear()
    mobile.send_keys("0300123456")

    time.sleep(5)

    # 6. Verify the entered values before closing
    male_radio = driver.find_element(By.ID, "gender-radio-1")
    print("First Name:", first_name.get_attribute("value"))
    print("Last Name:", last_name.get_attribute("value"))
    print("Email:", email.get_attribute("value"))
    print("Gender (Male) selected:", male_radio.is_selected())
    print("Mobile Number:", mobile.get_attribute("value"))

    # 7. Ensure target folder exists and save screenshot
    base_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    screenshot_path = os.path.abspath(
        os.path.join(base_dir, "..", "..", "Output", "screenshots", "task01_registration_form.png")
    )
    os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
    driver.save_screenshot(screenshot_path)
    print("Screenshot saved to:", screenshot_path)

finally:
    # 8. Close the browser even if an assertion or step fails
    driver.quit()