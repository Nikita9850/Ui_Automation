from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

# Open URL
driver.get("https://demo.nopcommerce.com/")
time.sleep(5)

#driver.find_element(By.XPATH,"/html/body/div[6]/div[2]/ul[1]/li[4]/a").click()

#driver.find_element(By.LINK_TEXT,"Digital downloads").click()

#driver.find_element(By.PARTIAL_LINK_TEXT,"Digital ").click()

#Print Total No links
Links = driver.find_elements(By.TAG_NAME,'a')
print("Total no of links:" , len(Links))

#Print all links name
for New in Links:
    print(New.text)

driver.quit()