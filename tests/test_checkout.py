
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from config.config import VALID_USERNAME, VALID_PASSWORD


def open_checkout(driver):

    # Login
    login = LoginPage(driver)
    login.login(VALID_USERNAME, VALID_PASSWORD)

    wait = WebDriverWait(driver, 15)

    # Wait for products page
    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_item")
        )
    )

    # Add product to cart
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    ).click()

    # Open cart
    wait.until(
        EC.element_to_be_clickable(
            (By.CLASS_NAME, "shopping_cart_link")
        )
    ).click()

    # Click checkout
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "checkout")
        )
    ).click()

    # Wait for checkout information page
    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "first-name")
        )
    )


# TC11: Verify checkout with empty details
def test_checkout_empty_details(driver):

    open_checkout(driver)

    checkout = CheckoutPage(driver)

    # Click continue without entering details
    checkout.click_continue()

    error = checkout.get_error_message()

    assert "First Name is required" in error


# TC12: Verify checkout with valid details
def test_checkout_valid_details(driver):

    open_checkout(driver)

    checkout = CheckoutPage(driver)

    checkout.enter_first_name("Shreya")
    checkout.enter_last_name("Hegde")
    checkout.enter_postal_code("560001")

    checkout.click_continue()

    assert "checkout-step-two.html" in driver.current_url


# TC13: Verify successful order placement
def test_successful_order(driver):

    open_checkout(driver)

    checkout = CheckoutPage(driver)

    checkout.enter_first_name("Shreya")
    checkout.enter_last_name("Hegde")
    checkout.enter_postal_code("560001")

    checkout.click_continue()
    checkout.click_finish()

    success_message = checkout.get_success_message()

    assert "Thank you for your order" in success_message
