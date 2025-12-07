from pages.login import LoginPage
from pages.cart_page import CartPage


def test_flow(driver):
    login = LoginPage(driver)
    cart = CartPage(driver)

    login.perform_login()
    login.verify_login_assertion()
    cart.verify_add_to_cart()
    cart.checkout()
    cart.validate_order_completion()
