
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage
from config.config import VALID_USERNAME, VALID_PASSWORD


def login_to_website(driver):

    login = LoginPage(driver)
    login.login(VALID_USERNAME, VALID_PASSWORD)

    WebDriverWait(driver, 15).until(
        lambda d: "inventory.html" in d.current_url
    )


def logout(driver):

    wait = WebDriverWait(driver, 15)

    # Open the menu using the current DOM element.
    wait.until(
        lambda d: d.execute_script("""
            const menu = document.querySelector(
                '#react-burger-menu-btn'
            );

            if (menu) {
                menu.click();
                return true;
            }

            return false;
        """)
    )

    # Wait for the logout link to appear in the DOM.
    wait.until(
        lambda d: d.execute_script("""
            return document.querySelector(
                '#logout_sidebar_link'
            ) !== null;
        """)
    )

    # Click logout using JavaScript.
    wait.until(
        lambda d: d.execute_script("""
            const logout = document.querySelector(
                '#logout_sidebar_link'
            );

            if (logout) {
                logout.click();
                return true;
            }

            return false;
        """)
    )

    # Confirm that the login page is displayed.
    wait.until(
        lambda d: "saucedemo.com" in d.current_url
        and "inventory.html" not in d.current_url
    )

    wait.until(
        lambda d: len(
            d.find_elements(By.ID, "login-button")
        ) > 0
    )


# TC14: Verify successful logout
def test_successful_logout(driver):

    login_to_website(driver)
    logout(driver)

    assert "inventory.html" not in driver.current_url

    assert driver.find_element(
        By.ID, "login-button"
    ).is_displayed()


# TC15: Verify products page cannot be accessed after logout
def test_products_access_after_logout(driver):

    login_to_website(driver)
    logout(driver)

    # Try accessing the products page directly.
    driver.get("https://www.saucedemo.com/inventory.html")

    wait = WebDriverWait(driver, 15)

    # The website should redirect the user to the login page.
    wait.until(
        lambda d: "inventory.html" not in d.current_url
    )

    assert driver.find_element(
        By.ID, "login-button"
    ).is_displayed()
