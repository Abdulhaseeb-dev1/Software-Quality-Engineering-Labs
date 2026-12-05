# Task 04 (Exercise 6) — Dropdown Selection
# Locates a standard HTML select dropdown, selects options by visible text,
# index, and value, and prints the selected option after each action.

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# 1. Launch Chrome browser (eager mode avoids waiting on slow third-party ads)
options = webdriver.ChromeOptions()
options.page_load_strategy = "eager"
driver = webdriver.Chrome(options=options)
driver.maximize_window()

# 2. Navigate to DemoQA select menu page (Old Style Select Menu is a standard <select>)
driver.get("https://demoqa.com/select-menu")
time.sleep(2)

# 3. Locate the standard <select> element and wrap it with Select
dropdown_element = driver.find_element(By.ID, "oldSelectMenu")
driver.execute_script("arguments[0].scrollIntoView(true);", dropdown_element)
select = Select(dropdown_element)

# 4. Select by visible text
select.select_by_visible_text("Green")
time.sleep(1)
print("Selected by visible text:", select.first_selected_option.text)

# 5. Select by index (0-based)
select.select_by_index(3)
time.sleep(1)
print("Selected by index (3):", select.first_selected_option.text)

# 6. Select by value
select.select_by_value("5")
time.sleep(1)
print("Selected by value ('5'):", select.first_selected_option.text)

# Save screenshot to Lab-03/Output/screenshots
screenshot_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "Output", "screenshots", "task04_dropdown_selection.png")
)
driver.save_screenshot(screenshot_path)

# 7. Close the browser
driver.quit()
