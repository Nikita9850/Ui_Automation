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
time.sleep(10)  # Use WebDriverWait in production code
driver.find_element(By.XPATH,loc.Org_username ).send_keys(Input.ORG_Username)
driver.find_element(By.XPATH, loc.Org_Pass).send_keys(Input.ORG_Password)
time.sleep(5)
driver.find_element(By.XPATH,loc.Org_Click).click()
time.sleep(10)
Link = driver.find_elements(By.XPATH,loc.Hamberger_Links)
print(len(Link))
assert (len(Link)) == 12 , "Link not matched"
driver.find_element(By.XPATH,loc.Hamburger_Admin).click()
time.sleep(5)
Actual_Text = driver.find_element(By.XPATH, loc.Admin_Text).text
print(Actual_Text)
assert Actual_Text.strip() == Input.Admin.strip()





driver.close()

