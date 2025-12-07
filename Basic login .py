from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib3.util import wait

from methood import login

# Initialize Chrome WebDriver
driver = webdriver.Chrome()

# Maximize browser window
driver.maximize_window()

# Open the OrangeHRM demo login page

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

# Call login function
login(driver, "Admin", "admin123")
# Wait for some seconds to view the result (optional)
login(driver, "Admin", "invalid")

# Close the browser
driver.quit()
