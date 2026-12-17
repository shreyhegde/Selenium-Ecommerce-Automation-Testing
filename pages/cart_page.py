
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ITEM_NAMES = (
        By.CSS_SELECTOR,
        ".cart_item .inventory_item_name"
    )
    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def get_cart_items(self):
        self.wait.until(EC.url_contains("cart.html"))
        return self.driver.find_elements(*self.CART_ITEMS)

    def get_cart_badge(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return badges[0].text if badges else None

    def get_cart_item_names(self):
        self.wait.until(EC.url_contains("cart.html"))

        self.wait.until(
            lambda driver: len(
                driver.find_elements(*self.CART_ITEMS)
            ) > 0
        )

        return self.driver.execute_script("""
            return Array.from(
                document.querySelectorAll(
                    '.cart_item .inventory_item_name'
                )
            ).map(element => element.textContent.trim());
        """)

    def remove_backpack(self):
        self.wait.until(EC.url_contains("cart.html"))

        # Use JavaScript to click the current button in the DOM.
        self.wait.until(
            lambda driver: driver.execute_script("""
                const button = document.querySelector(
                    '#remove-sauce-labs-backpack'
                );

                if (button) {
                    button.click();
                    return true;
                }

                return false;
            """)
        )

        # Wait until the backpack is removed.
        self.wait.until(
            lambda driver: len(
                driver.find_elements(*self.CART_ITEMS)
            ) == 0
        )

    def click_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()
