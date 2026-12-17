import os
import pytest
from selenium import webdriver
from config.config import BASE_URL


@pytest.fixture
def driver():

    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get(BASE_URL)

    yield browser

    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        browser = item.funcargs.get("driver")

        if browser:
            os.makedirs("screenshots", exist_ok=True)

            filename = f"screenshots/{item.name}.png"
            browser.save_screenshot(filename)

            print(f"\nScreenshot saved: {filename}")