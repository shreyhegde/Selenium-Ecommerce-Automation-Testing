
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (
        By.CSS_SELECTOR,
        "[data-test='error']"
    )
    COMPLETE_HEADER = (
        By.CLASS_NAME,
        "complete-header"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def enter_first_name(self, first_name):
        field = self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        )
        field.clear()
        field.send_keys(first_name)

    def enter_last_name(self, last_name):
        field = self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME)
        )
        field.clear()
        field.send_keys(last_name)

    def enter_postal_code(self, postal_code):
        field = self.wait.until(
            EC.visibility_of_element_located(self.POSTAL_CODE)
        )
        field.clear()
        field.send_keys(postal_code)

    def click_continue(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

    def click_finish(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
        ).click()

    def click_cancel(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CANCEL_BUTTON)
        ).click()

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).text

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_HEADER)
        ).text
