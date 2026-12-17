# TEST CASES
## Automated Testing of an E-Commerce Website Using Selenium WebDriver

Website: https://www.saucedemo.com/

| Test Case ID | Module | Test Scenario | Expected Result |
|---|---|---|---|
| TC01 | Login | Login with valid credentials | User successfully logs in |
| TC02 | Login | Login with invalid username | Error message is displayed |
| TC03 | Login | Login with invalid password | Error message is displayed |
| TC04 | Login | Login with empty fields | Required-field error is displayed |
| TC05 | Products | Verify products are displayed | Product list is visible |
| TC06 | Products | Sort products by price | Products are sorted from low to high |
| TC07 | Products | View product details | Selected product details are displayed |
| TC08 | Cart | Add product to cart | Cart badge displays 1 |
| TC09 | Cart | Remove product from cart | Cart becomes empty |
| TC10 | Cart | Verify product in cart | Correct product name is displayed |
| TC11 | Checkout | Continue with empty customer details | Required-field error is displayed |
| TC12 | Checkout | Enter valid customer details | Checkout overview is displayed |
| TC13 | Checkout | Complete an order | Order confirmation is displayed |
| TC14 | Logout | Logout from the application | User returns to login page |
| TC15 | Logout | Access inventory after logout | User is redirected to login page |

## Testing Tools

- Python
- Selenium WebDriver
- Pytest
- pytest-html
- Google Chrome

## Testing Approach

The project uses the Page Object Model (POM) design pattern.
Each application page has a separate Python class, while
test scenarios are maintained in separate Pytest files.