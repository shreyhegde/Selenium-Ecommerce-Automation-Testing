
from selenium import webdriver

try:
    print("Starting Selenium automation...")

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.saucedemo.com/")

    print("Website opened successfully!")
    print("Page title:", driver.title)

    assert "Swag Labs" in driver.title

    print("TEST PASSED: Selenium is working!")

finally:
    driver.quit()
