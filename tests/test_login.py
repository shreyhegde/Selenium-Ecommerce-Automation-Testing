from pages.login_page import LoginPage
from config.config import (
    VALID_USERNAME,
    VALID_PASSWORD,
    INVALID_USERNAME,
    INVALID_PASSWORD
)


# TC01: Verify login with valid credentials
def test_valid_login(driver):

    login = LoginPage(driver)
    login.login(VALID_USERNAME, VALID_PASSWORD)

    assert "inventory" in driver.current_url


# TC02: Verify login with invalid username
def test_invalid_username(driver):

    login = LoginPage(driver)
    login.login(INVALID_USERNAME, VALID_PASSWORD)

    assert "do not match" in login.get_error_message()


# TC03: Verify login with invalid password
def test_invalid_password(driver):

    login = LoginPage(driver)
    login.login(VALID_USERNAME, INVALID_PASSWORD)

    assert "do not match" in login.get_error_message()


# TC04: Verify login with empty fields
def test_empty_login(driver):

    login = LoginPage(driver)
    login.click_login()

    assert "Username is required" in login.get_error_message()