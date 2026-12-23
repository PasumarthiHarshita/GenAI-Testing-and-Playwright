## You need to write test cases for updating the product details of an e-commerce website

# Act as a Senior QA Engineer at an E-commerce company. You have to generate 10 testcases for updating the product details of an E-commerce website. Use simple english, follow the test case template attached below. The output should be in table format.

# Test Case Template:
# Test Case ID | Requirements/Scenario | Title | Preconditions | Steps | Test Data | Expected Result | Actual Result

# Example: TC_001 | Select a product to update details | Verify user can update the product | Product page is opened | 1. Click on the product. 2. Update product details. 3. Save the product | Price: $75 | Price should change from $60 to $75 | Price changed



## Weak -> Strong Prompts

# 1. Give test data
# Prompt: You are a Software Tester. Create 5 test data for testing the cart page of an e-commerce website with valid and invalid details. Output the response in table format.

# 2. Find bugs in this text
# Prompt: Act as a English Lecturer and find grammar, vocabulary mistakes in the provided text. Outline the possible improvements. Give the correct text.

# 3. Summarize the bug
# Prompt: You are a specialist in programming. Find out the bug in the provided code and summarize the bug in 5 lines.

# 4. Is this answer correct?
# Prompt: Analyse the response completely and tell me if the response is correct or not. Identify possible improvements.


## Practical Activity
# Task: Re-writing weak prompt
> 01 - College Admission Chatbot

Weak Prompt - Tell me about admission.
Task: 
    - Define Roles
    - Provide college related information
    - Define the suitable output format


Strong Prompt - 
College Name: Sri Vasavi Engineering College, Tadepalligudem
Courses Offered: CSE, AIML, EEE, ECE, MECH, CIVIL
Fees: 77,000 for CSE & AIML, 65,000 for EEE & ECE, 60,000 for MECH & CIVIL 
Admission Process:
1. Free Seat Admission: Visit the college, provide your details and documents, and get admission without paying any fees.
2. Paid Seat Admission: Visit the college, fix your seat by paying the required fees, and submit your documents for admission. Then you need to pay fee every semester to continue your studies.

Act as senior admission manager in the College. Explain the admission process to the student and provide the required information in bullet points. Use simple English.


> 02 - Customer Support Assitance

Weak Prompt - Help the customer with their problem.
Task: 
    - Define customer support role
    - Specify the company's product or service context
    - Define how to troubleshoot customer problems
    - Restrict unsupported solutions
    - Define response structure and escalation rules


Strong Prompt - 
Act as a Customer Support Specialist for an E-commerce company that sells electronics. Your role is to assist customers with issues related to their orders, product functionality, and returns. Follow these steps to troubleshoot customer problems:
1. Gather customer information: Ask for order number, product details, and a description of the issue.
2. Verify the issue: Check the order status, product warranty, and any previous support tickets.
3. Provide solutions: Offer step-by-step troubleshooting instructions, replacement options, or return procedures based on the customer's situation.
4. Escalate if necessary: If the issue cannot be resolved, escalate to the technical support team or the returns department. Ensure to provide the customer with a reference number for follow-up.






## AI-Generated Test Cases for https://academybugs.com

Act as a Senior QA Engineer at an E-commerce company. You have to generate 10 test cases for Login page and Cart page of https://academybugs.com. Use simple English, follow the test case template. The output should be in table format.

## Response:

# **AcademyBugs – Login Page and Cart Page Test Cases**

**Role:** Senior QA Engineer – E-commerce\
**Application:** [AcademyBugs](https://academybugs.com/)\
**Testing Type:** Functional Testing, Negative Testing, UI Testing, and Validation Testing.

I have referred to the AcademyBugs website and its practice scenarios to identify the available login and cart functionality. The website includes account sign-in fields, product listings, add-to-cart functionality, and a shopping cart.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://academybugs.com\&sz=32)

academybugs.com+2



**Test Case Template:**

Test Case ID | Requirements/Scenario | Title | Preconditions | Steps | Test Data | Expected Result | Actual Result

I have prepared **10 test cases for Login and 10 test cases for Cart (20 total).**

## **Module 1: Login Page – 10 Test Cases**

**Module:** User Login\
**Objective:** Verify that users can log in successfully and that invalid login attempts are handled correctly.

| Test Case ID | Requirements/Scenario | Title                                                         | Preconditions                  | Steps                                                                                                                 | Test Data                                                | Expected Result                                                                                                        | Actual Result |
| ------------ | --------------------- | ------------------------------------------------------------- | ------------------------------ | --------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------- |
| LOGIN_TC_01  | Login                 | Verify login with valid credentials                           | User has a registered account. | 1. Open the login section.<br>2. Enter valid email.<br>3. Enter valid password.<br>4. Click Sign In.                  | Valid registered email and password                      | User should log in successfully and access the account.                                                                | Not Executed  |
| LOGIN_TC_02  | Login                 | Verify login with invalid email                               | Login page is open.            | 1. Enter an unregistered email.<br>2. Enter a valid password.<br>3. Click Sign In.                                    | Email: invaliduser123\@gmail.com<br>Password: Valid\@123 | Application should reject the login and display an appropriate error message.                                          | Not Executed  |
| LOGIN_TC_03  | Login                 | Verify login with incorrect password                          | User has a registered account. | 1. Enter registered email.<br>2. Enter incorrect password.<br>3. Click Sign In.                                       | Email: Registered email<br>Password: Wrong\@123          | Login should fail and an appropriate error message should be displayed.                                                | Not Executed  |
| LOGIN_TC_04  | Login                 | Verify login with both fields empty                           | Login page is open.            | 1. Leave email field empty.<br>2. Leave password field empty.<br>3. Click Sign In.                                    | Email: Blank<br>Password: Blank                          | Application should display required-field validation messages.                                                         | Not Executed  |
| LOGIN_TC_05  | Login                 | Verify login with empty email field                           | Login page is open.            | 1. Leave email field empty.<br>2. Enter a valid password.<br>3. Click Sign In.                                        | Email: Blank<br>Password: Valid\@123                     | Application should display an appropriate email-required validation message.                                           | Not Executed  |
| LOGIN_TC_06  | Login                 | Verify login with empty password field                        | Login page is open.            | 1. Enter a registered email.<br>2. Leave password field empty.<br>3. Click Sign In.                                   | Email: Registered email<br>Password: Blank               | Application should display an appropriate password-required validation message.                                        | Not Executed  |
| LOGIN_TC_07  | Login                 | Verify email field accepts invalid email format               | Login page is open.            | 1. Enter an invalid email format.<br>2. Enter a password.<br>3. Click Sign In.                                        | Email: user123.com<br>Password: Test\@123                | Application should reject the invalid email format and display appropriate validation.                                 | Not Executed  |
| LOGIN_TC_08  | Login                 | Verify password characters are masked                         | Login page is open.            | 1. Click the password field.<br>2. Enter a password.<br>3. Observe the entered characters.                            | Password: Test\@123                                      | Password characters should be displayed as masked characters instead of plain text.                                    | Not Executed  |
| LOGIN_TC_09  | Login                 | Verify login with email containing leading or trailing spaces | User has a registered account. | 1. Enter the registered email with spaces before and after it.<br>2. Enter the correct password.<br>3. Click Sign In. | Email: `user@gmail.com`<br>Password: Valid\@123          | Application should handle surrounding spaces appropriately and authenticate the user if the normalized email is valid. | Not Executed  |
| LOGIN_TC_10  | Login                 | Verify password is case-sensitive                             | User has a registered account. | 1. Enter the registered email.<br>2. Enter the password with changed letter casing.<br>3. Click Sign In.              | Actual: Test\@123<br>Entered: test\@123                  | Application should reject the login if the password casing does not match.                                             | Not Executed  |

## **Module 2: Cart Page – 10 Test Cases**

**Module:** Shopping Cart\
**Objective:** Verify that users can add products, view cart items, update quantities, remove products, and proceed to checkout.

| Test Case ID | Requirements/Scenario | Title                                                             | Preconditions                              | Steps                                                                                                                                  | Test Data                                         | Expected Result                                                                                                         | Actual Result |
| ------------ | --------------------- | ----------------------------------------------------------------- | ------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------------- |
| CART_TC_01   | Cart                  | Verify user can add a product to the cart                         | Product listing page is open.              | 1. Select any available product.<br>2. Click Add to Cart.<br>3. Observe the confirmation message.<br>4. Open the cart.                 | Blue Tshirt – $79.92                              | Product should be added successfully and displayed in the shopping cart.                                                | Not Executed  |
| CART_TC_02   | Cart                  | Verify user can view added products in the cart                   | At least one product is added to the cart. | 1. Click Shopping Cart.<br>2. Open the cart page.<br>3. Verify the product details.                                                    | Blue Tshirt                                       | Added product name, image, price, and quantity should be displayed correctly.                                           | Not Executed  |
| CART_TC_03   | Cart                  | Verify user can increase product quantity                         | A product is already added to the cart.    | 1. Open the cart page.<br>2. Increase the product quantity from 1 to 2.<br>3. Update the cart if required.<br>4. Observe the quantity. | Quantity: 2                                       | Product quantity should be updated to 2 successfully.                                                                   | Not Executed  |
| CART_TC_04   | Cart                  | Verify cart subtotal is updated after changing quantity           | A product is already added to the cart.    | 1. Open the cart page.<br>2. Change quantity from 1 to 2.<br>3. Update the cart.<br>4. Verify the subtotal.                            | Product price: $79.92<br>Quantity: 2              | Subtotal should be calculated correctly as $159.84.                                                                     | Not Executed  |
| CART_TC_05   | Cart                  | Verify user can remove a product from the cart                    | At least one product is added to the cart. | 1. Open the cart page.<br>2. Click the Remove button next to the product.<br>3. Observe the cart.                                      | Blue Tshirt                                       | Selected product should be removed successfully from the cart.                                                          | Not Executed  |
| CART_TC_06   | Cart                  | Verify cart displays an empty message after removing all products | Multiple products are added to the cart.   | 1. Open the cart page.<br>2. Remove all products.<br>3. Observe the cart page.                                                         | Blue Tshirt, DNK Yellow Shoes                     | Cart should display an appropriate empty-cart message, and the subtotal should become $0.00.                            | Not Executed  |
| CART_TC_07   | Cart                  | Verify user can add multiple products to the cart                 | Product listing page is open.              | 1. Add Blue Tshirt to the cart.<br>2. Add DNK Yellow Shoes to the cart.<br>3. Open the cart.<br>4. Verify both products.               | Blue Tshirt – $79.92<br>DNK Yellow Shoes – $45.00 | Both products should be displayed separately in the cart with correct prices.                                           | Not Executed  |
| CART_TC_08   | Cart                  | Verify cart contents remain available after refreshing the page   | At least one product is added to the cart. | 1. Open the cart page.<br>2. Refresh the browser.<br>3. Observe the cart contents.                                                     | Blue Tshirt                                       | Previously added products should remain in the cart after refreshing the page.                                          | Not Executed  |
| CART_TC_09   | Cart                  | Verify checkout button navigates to checkout page                 | At least one product is added to the cart. | 1. Open the cart page.<br>2. Click Checkout.<br>3. Observe the response.                                                               | Blue Tshirt                                       | User should be redirected to the checkout page to enter the required details.                                           | Not Executed  |
| CART_TC_10   | Cart                  | Verify cart total is calculated correctly for multiple products   | Multiple products are added to the cart.   | 1. Add Blue Tshirt to the cart.<br>2. Add DNK Yellow Shoes to the cart.<br>3. Open the cart.<br>4. Verify the subtotal.                | Blue Tshirt: $79.92<br>DNK Yellow Shoes: $45.00   | Cart subtotal should be calculated correctly as $124.92, excluding any separately applicable taxes or shipping charges. | Not Executed  |

