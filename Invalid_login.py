import time

from selenium import webdriver
from selenium.webdriver.common.by import By
import locatorspratice as loc
import Test_Data as Input

driver = webdriver.Chrome()
driver.maximize_window()

driver.get(Input.URL)



driver.find_element(By.ID, loc.Login_tab).click()
time.sleep(5)

driver.find_element(By.XPATH, loc.User_Name).send_keys(Input.Invalid_username)
time.sleep(5)
driver.find_element(By.XPATH,loc.Password).send_keys(Input.Password)
time.sleep(5)
driver.find_element(By.XPATH, loc.Click_btn).click()
time.sleep(10)
Error_Message = driver.find_element(By.XPATH , loc.Error_message).text
print(Error_Message)
if Error_Message == Input.Actual_Invalid_output:
    print('Test case passed')
else:
    print('Test case failed')
driver.close()
