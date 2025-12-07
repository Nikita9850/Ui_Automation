from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, username="Admin", password="admin123"):
    """Login function for OrangeHRM"""
    wait = WebDriverWait(driver, 30)

    # Wait until username field is visible
    wait.until(EC.visibility_of_element_located((By.NAME, "username")))

    # Enter username and password
    driver.find_element(By.NAME, "username").send_keys(username)
    driver.find_element(By.NAME, "password").send_keys(password)

    # Click the login button
    driver.find_element(
        By.XPATH,
        '//button[@class="oxd-button oxd-button--medium oxd-button--main orangehrm-login-button"]'
    ).click()

    # ✅ Wait until dashboard is visible after login
    wait.until(EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
    print("✅ Login successful! Dashboard loaded.")
