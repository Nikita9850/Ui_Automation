import time
from selenium.webdriver.common.by import By
from Test import login_to_orangehrm

# Call the function and get driver
driver = login_to_orangehrm()

# Navigate to Leave → My Leave
driver.find_element(By.XPATH, '//span[text()="Leave"]').click()
time.sleep(2)
driver.find_element(By.XPATH, '//a[text()="My Leave"]').click()   # FIXED
time.sleep(2)

# Click From Date calendar icon
#driver.find_element(By.XPATH, "(//i[contains(@class,'bi-calendar')])[1]").click()
#time.sleep(2)
driver.find_element(By.XPATH,'(//i[@class="oxd-icon bi-calendar oxd-date-input-icon"])[1]').click()
time.sleep(2)
