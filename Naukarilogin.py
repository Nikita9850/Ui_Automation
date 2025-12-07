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

driver.find_element(By.XPATH, loc.User_Name).send_keys(Input.User_name)
time.sleep(5)
driver.find_element(By.XPATH,loc.Password).send_keys(Input.Password)
time.sleep(5)
driver.find_element(By.XPATH, loc.Click_btn).click()
time.sleep(10)
Actual_title =  driver.title
Exp_title ="Home | Mynaukri"
if Actual_title == Exp_title:
    print('test_passed')
else:
    print('test failed')

driver.find_element(By.XPATH,loc.Hambergur_menu).click()
time.sleep(5)
driver.find_element(By.XPATH,loc.Logout_tab).click()

driver.close()