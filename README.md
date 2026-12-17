# Automated Testing of an E-Commerce Website Using Selenium WebDriver

A Python-based web automation testing project using Selenium WebDriver and Pytest to validate the core functionalities of an e-commerce website.

## 1. Project Overview

This project focuses on automating functional testing of an e-commerce website using **Selenium WebDriver, Python and Pytest**.

The [SauceDemo](https://www.saucedemo.com/) website is used as the testing platform to validate important functionalities such as user login, product display, shopping cart operations, checkout and logout.

The project follows the **Page Object Model (POM)** design pattern to maintain a structured and reusable automation framework.

## 2. Objectives

- Automate website testing using Selenium WebDriver.
- Verify valid and invalid login scenarios.
- Test product display, sorting and details.
- Validate shopping cart operations.
- Test checkout functionality and form validation.
- Verify logout and restricted page access.
- Generate HTML test execution reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| Pytest | Test execution framework |
| Pytest-HTML | HTML test reporting |
| Google Chrome | Browser under testing |
| Visual Studio Code | Development environment |

## 4. Project Architecture

The project follows the Page Object Model (POM), separating page-related actions from test cases.

```text
Selenium_Mini_Project/
│
├── config/
│   └── config.py
│
├── pages/
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_products.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_logout.py
│
├── screenshots/
├── reports/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── TEST_CASES.md
└── README.md
```

## 5. Modules and Test Cases

A total of **15 automated test cases** are implemented across five modules.

| Module | Test Cases |
|---|---:|
| Login Testing | 4 |
| Product Testing | 3 |
| Shopping Cart Testing | 3 |
| Checkout Testing | 3 |
| Logout Testing | 2 |
| **Total** | **15** |

### Functionalities Tested

- **Login:** Valid login, invalid username, invalid password and empty login.
- **Products:** Product display, sorting and product details.
- **Shopping Cart:** Adding products, removing products and verifying cart details.
- **Checkout:** Empty field validation, valid customer details and successful order placement.
- **Logout:** Successful logout and restricted access after logout.

## 6. Installation and Execution

### Prerequisites

- Python installed
- Google Chrome installed
- Visual Studio Code
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/shreyhegde/Selenium-Ecommerce-Automation-Testing.git
```

### Step 2: Navigate to the project folder

```bash
cd Selenium-Ecommerce-Automation-Testing
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Execute all test cases

```bash
pytest tests -v -s
```

### Step 7: Generate the HTML test report

```bash
pytest tests -v -s --html=reports/report.html --self-contained-html
```

The generated report is saved in the `reports` directory.

## 7. Test Execution Results

The project was successfully executed with all 15 automated test cases passing.

| Execution Metric | Result |
|---|---:|
| Total Test Cases | 15 |
| Passed | 15 |
| Failed | 0 |
| Skipped | 0 |
| Pass Percentage | 100% |

**Final Status: All 15 test cases passed successfully.**

## 8. Screenshots and Reports

- Test execution screenshots are saved in the `screenshots` folder when failures occur.
- An HTML test execution report is generated using Pytest-HTML.
- The report provides a summary of passed, failed and skipped test cases.

## 9. Key Learnings

Through this project, I gained practical experience in:

- Browser automation using Selenium WebDriver.
- Writing and executing test cases using Pytest.
- Implementing the Page Object Model.
- Handling dynamic web elements and explicit waits.
- Debugging Selenium exceptions.
- Generating and analysing HTML test reports.

## 10. Conclusion

This project demonstrates the application of Selenium WebDriver and Python in automating functional testing of an e-commerce website.

It provided hands-on experience in test automation, debugging, test execution and reporting while demonstrating how repetitive manual testing activities can be automated.

---

**Project:** Automated Testing of an E-Commerce Website Using Selenium WebDriver  
**Testing Website:** [SauceDemo](https://www.saucedemo.com/)  
**Repository:** [GitHub](https://github.com/shreyhegde/Selenium-Ecommerce-Automation-Testing)
