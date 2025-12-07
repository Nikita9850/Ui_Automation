from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

import locator
import test_data
from pages.base_page import BasePage


class CartPage(BasePage):

    def verify_add_to_cart(self):
        first_item = self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, locator.first_item_text)
        )).text

        second_item = self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, locator.second_item_text)
        )).text

        expected = [first_item, second_item]

        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, locator.Item_one))).click()
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, locator.Item_two))).click()
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, locator.Add_to_cart))).click()

        cart_first = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, locator.First_added_item)
        )).text

        cart_second = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, locator.Second_added_item)
        )).text

        actual = [cart_first, cart_second]

        assert expected == actual, "Items mismatch in cart"
        print("Items added correctly!")

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, locator.Checkout))).click()

        self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, locator.First_Name_Loc)
        )).send_keys(test_data.First_Name)

        self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, locator.Last_Name_Loc)
        )).send_keys(test_data.Last_Name)

        self.wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, locator.Postal_Code_Loc)
        )).send_keys(test_data.Postal_Code)

        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, locator.Continue_btn))).click()
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, locator.Finish_btn))).click()

    def validate_order_completion(self):
        message = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, locator.completion_Message)
        )).text.strip()

        assert message == test_data.Expected_Completion_Message
        print("Order Completed Successfully!")
