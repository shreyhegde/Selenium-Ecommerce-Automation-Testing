from pages.login_page import LoginPage
from pages.products_page import ProductsPage

from config.config import VALID_USERNAME, VALID_PASSWORD


def login_to_website(driver):
    LoginPage(driver).login(VALID_USERNAME, VALID_PASSWORD)


# TC05: Verify products are displayed
def test_products_display(driver):

    login_to_website(driver)

    products = ProductsPage(driver)
    product_list = products.get_products()

    assert len(product_list) > 0


# TC06: Verify products can be sorted by price
def test_product_sorting(driver):

    login_to_website(driver)

    products = ProductsPage(driver)
    products.sort_by_price_low_to_high()

    prices = products.get_product_prices()

    assert prices == sorted(prices)


# TC07: Verify product details
def test_product_details(driver):

    login_to_website(driver)

    products = ProductsPage(driver)
    products.open_product("Sauce Labs Backpack")

    assert products.get_product_details() == "Sauce Labs Backpack"