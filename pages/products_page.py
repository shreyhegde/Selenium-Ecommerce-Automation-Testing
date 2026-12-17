from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:

    PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_DETAILS_NAME = (By.CLASS_NAME, "inventory_details_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def get_products(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCT_ITEMS)
        )

    def get_product_names(self):
        return [
            item.text
            for item in self.driver.find_elements(*self.PRODUCT_NAMES)
        ]

    def get_product_prices(self):
        prices = self.driver.find_elements(*self.PRODUCT_PRICES)

        return [
            float(price.text.replace("$", ""))
            for price in prices
        ]

    def sort_by_price_low_to_high(self):
        dropdown = self.wait.until(
            EC.element_to_be_clickable(self.SORT_DROPDOWN)
        )

        Select(dropdown).select_by_value("lohi")

        self.wait.until(
            lambda driver:
            self.get_product_prices() == sorted(self.get_product_prices())
        )

    def open_product(self, product_name):

        products = self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCT_NAMES)
        )

        for product in products:
            if product.text.strip() == product_name:
                product.click()

                self.wait.until(
                    EC.visibility_of_element_located(
                        self.PRODUCT_DETAILS_NAME
                    )
                )
                return

        raise ValueError(f"Product not found: {product_name}")

    def get_product_details(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.PRODUCT_DETAILS_NAME
            )
        )

        return element.text.strip()

    def add_backpack_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        ).click()

    def open_cart(self):
        self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()