from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import locatorspratice as loc
import Test_Data as Input

# Initialize driver
driver = webdriver.Chrome()
driver.maximize_window()

# Open URL
driver.get(Input.ORG_Url)

# Wait for page to fully load
time.sleep(5)  # Use WebDriverWait in production code
driver.find_element(By.NAME, loc.ORG_User_Name).send_keys(Input.ORG_Username)
driver.find_element(By.NAME,loc.ORG_Pass).send_keys(Input.ORG_Password)
time.sleep(5)
driver.find_element(By.XPATH,loc.ORG_CLICK_BTN).click()
time.sleep(10)
one_title = driver.title
exp_title = "OrangeHRM"
if one_title == exp_title:
    print("Test case passes")
else:
    print("Test case Fail")

driver.close()

