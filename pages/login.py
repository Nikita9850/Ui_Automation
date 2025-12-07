from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

import locator
import test_data
from pages.base_page import BasePage


class LoginPage(BasePage):

    def perform_login(self):
        self.driver.get(test_data.url)

        self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, locator.username)
        )).send_keys(test_data.username)

        self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, locator.password)
        )).send_keys(test_data.password)

        self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, locator.login_button)
        )).click()

    def verify_login_assertion(self):
        assert "inventory" in self.driver.current_url, "Login failed!"

        title = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, locator.Product_text)
        ))

        assert title.is_displayed(), "Products title not visible"
        print("Login Successful!")
