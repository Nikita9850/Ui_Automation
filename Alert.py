
from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.maximize_window()

# Open URL
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
time.sleep(5)

driver.find_element(By.XPATH,'//button[@onclick="jsPrompt()"]').click()
time.sleep(5)
alertwindows = driver.switch_to .alert
print(alertwindows.text)

alertwindows.send_keys('Welcome To Automation')
time.sleep(10)
alertwindows.accept()

# Check result
result = driver.find_element(By.ID, "result").text
print("Page says:", result)

driver.quit()

driver.quit()