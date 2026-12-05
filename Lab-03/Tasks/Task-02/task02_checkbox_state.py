# Task 02 (Exercise 4) — Checkbox State Verification
# Locates a checkbox, records its initial state with is_selected(),
# clicks it, verifies the new state, clicks it again, and verifies it
# returns to its original state.

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Launch Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

# 2. Navigate to a page with standard checkboxes
driver.get("https://the-internet.herokuapp.com/checkboxes")
time.sleep(2)

# 3. Locate the first checkbox
checkbox = driver.find_element(By.CSS_SELECTOR, "#checkboxes input:nth-of-type(1)")

# 4. Record initial state (do not assume it)
initial_state = checkbox.is_selected()
print("Initial checkbox state:", initial_state)

# 5. Click the checkbox and verify the new state
checkbox.click()
time.sleep(1)
after_first_click = checkbox.is_selected()
print("After first click:", after_first_click)
assert after_first_click != initial_state, "Checkbox state did not change after first click!"

# Save screenshot while toggled
screenshot_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task02_checkbox_state.png")
)
driver.save_screenshot(screenshot_path)

# 6. Click the checkbox again and verify it returns to the original state
checkbox.click()
time.sleep(1)
after_second_click = checkbox.is_selected()
print("After second click:", after_second_click)
assert after_second_click == initial_state, "Checkbox did not return to its initial state!"

print("Verification passed: checkbox toggled and returned to original state.")

# 7. Close the browser
driver.quit()
