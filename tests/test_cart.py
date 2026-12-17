
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.cart_page import CartPage
from config.config import VALID_USERNAME, VALID_PASSWORD


def login_and_add_product(driver):

    login = LoginPage(driver)
    login.login(VALID_USERNAME, VALID_PASSWORD)

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_item")
        )
    )

    add_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    )

    add_button.click()

    wait.until(
        EC.text_to_be_present_in_element(
            (By.CLASS_NAME, "shopping_cart_badge"),
            "1"
        )
    )


# TC08: Verify product can be added to cart
def test_add_product_to_cart(driver):

    login_and_add_product(driver)

    cart = CartPage(driver)

    assert cart.get_cart_badge() == "1"


# TC09: Verify product can be removed from cart
def test_remove_product_from_cart(driver):

    login_and_add_product(driver)

    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    cart = CartPage(driver)
    cart.remove_backpack()

    assert len(cart.get_cart_items()) == 0


# TC10: Verify product details in cart
def test_product_details_in_cart(driver):

    login_and_add_product(driver)

    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    cart = CartPage(driver)

    product_names = cart.get_cart_item_names()

    assert "Sauce Labs Backpack" in product_names
