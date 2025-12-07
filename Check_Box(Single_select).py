from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.maximize_window()

# Open URL
driver.get("https://testautomationpractice.blogspot.com/?m=1")
time.sleep(5)
# Click on single Checkbox
#driver.find_element(By.XPATH,'//input[@id="sunday"]').click()


# Click on Multiple Checkbox
#Checkbox = driver.find_elements( By.XPATH,'//*[@class="form-check-input" and (@type="checkbox")]')
#for i in range(len(Checkbox)):
   # Checkbox[i].click()


# Click on Sunday , saturday

#Checkbox = driver.find_elements( By.XPATH,'//*[@class="form-check-input" and (@type="checkbox")]')
#for Random_click in Checkbox:
  #  New = Random_click.get_attribute("id")
    #if New== "sunday"  or New=="saturday":
    # Random_click.click()
time.sleep(10)

# Click on last 2 checkbox
Checkbox = driver.find_elements( By.XPATH,'//*[@class="form-check-input" and (@type="checkbox")]')
for i in  range(len(Checkbox)-2,len(Checkbox)):
    Checkbox[i].click()

driver.quit()