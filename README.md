# Automated Testing of an E-Commerce Website Using Selenium WebDriver

## 1. Introduction

This project focuses on automating the testing of an
e-commerce website using Selenium WebDriver and Python.

The SauceDemo website is used to test important e-commerce
functionalities such as login, product selection, shopping
cart, checkout, and logout.

## 2. Objectives

- Automate website testing using Selenium WebDriver.
- Verify login functionality.
- Test product display and sorting.
- Validate shopping cart operations.
- Test the checkout process.
- Verify logout functionality.
- Generate automated test reports.

## 3. Technologies Used

- Python
- Selenium WebDriver
- Pytest
- pytest-html
- Google Chrome
- Visual Studio Code

## 4. Testing Framework

The project follows the Page Object Model (POM).

The application pages and test cases are maintained separately
to improve code reusability and maintainability.

## 5. Modules Tested

1. Login Testing
2. Product Testing
3. Shopping Cart Testing
4. Checkout Testing
5. Logout Testing

A total of 15 automated test cases are implemented.

## 6. Execution

Install the dependencies:

pip install -r requirements.txt

Run all test cases:

pytest tests -v -s

Generate an HTML report:

pytest tests -v -s --html=reports/report.html --self-contained-html

## 7. Expected Outcome

The automated tests verify the major functionalities of the
e-commerce website. Pytest displays the test execution results,
and pytest-html generates a detailed HTML report.

Screenshots are saved in the screenshots folder when tests fail.

## 8. Conclusion

This project demonstrates how Selenium WebDriver and Python
can be used to automate functional testing of an e-commerce
website. It reduces repetitive manual testing and provides
a structured approach to validating website functionality.