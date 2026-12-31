## Challenge 1: Bug Management System
Scenario: You are developing a simple bug tracking system for a software testing team.

Requirements:

1. Create a class called Bug.
2. Add attributes:
   - bug_id
   - summary
   - severity
   - status
3. Initialize status as "Open".
4. Create a method display() to print bug details.
5. Create a method close() that changes status to "Closed".
6. Create three bug objects and store them in a list.
7. Display all bugs using a loop.
8. Close the second bug and display its updated status.

Sample test data:
|Bug ID | Summary | Severity |
|--- | --- | --- |
| BUG101 | Login button not working | High
| BUG102 | Incorrect page title | Low
| BUG103 | Payment failure | Critical

Expected output concept:

```
BUG101 | Login button not working | High | Open
BUG102 | Incorrect page title | Low | Open
BUG103 | Payment failure | Critical | Open

After closing BUG102:

BUG102 | Incorrect page title | Low | Closed
```

---

## Challenge 2: Test Case Execution System

Scenario: You are testing a student registration application.

Requirements:

1. Create a class called TestCase.
2. Add attributes:
   - test_id
   - test_name
   - expected_result
   - actual_result
3. Create a method run():
   - If expected and actual results match, return "PASS".
   - Otherwise, return "FAIL".
4. Create a method report() that returns a one-line report.
5. Create five test case objects in a list.
6. Execute all test cases using a loop.
7. Count total PASS and FAIL results.

Sample test data:
| Test ID | Test Name | Expected | Actual |
| --- | --- | --- | --- |
| TC01 | Valid registration | Success | Success |
| TC02 | Invalid email | Error | Error |
| TC03 | Empty username | Error | Success |
| TC04 | Duplicate email | Error | Error |
| TC05 | Valid password | Success | Success |

Expected output concept:

```
TC01 | Valid registration | PASS
TC02 | Invalid email | PASS
TC03 | Empty username | FAIL
TC04 | Duplicate email | PASS
TC05 | Valid password | PASS

Total: 5
PASS: 4
FAIL: 1
```

---

## Challenge 3: API Testing System

Scenario: You are testing a REST API that returns HTTP status codes.

Requirements:

1. Create a class called APITest.
2. Add attributes:
   - test_id
   - endpoint
   - expected_status
   - actual_status
3. Create a method run():
   - If expected status equals actual status, return "PASS".
   - Otherwise, return "FAIL".
4. Create a method is_successful():
   - Return True if actual status is between 200 and 299.
   - Otherwise, return False.
5. Create a method report() that returns a one-line report.
6. Create four API test objects in a list.
7. Execute all tests using a loop.

Sample test data:

| Test ID | Endpoint     | Expected | Actual |
| ------- | ------------ | -------- | ------ |
| API01   | /students    | 200      | 200    |
| API02   | /students/10 | 200      | 404    |
| API03   | /login       | 401      | 401    |
| API04   | /register    | 201      | 201    |

Expected output concept:

```
API01 | /students | PASS | Successful: True
API02 | /students/10 | FAIL | Successful: False
API03 | /login | PASS | Successful: False
API04 | /register | PASS | Successful: True
```

---

## Challenge 4: GenAI Chatbot Testing System

Scenario: You are testing a college chatbot that answers student questions.

Requirements:

1. Create a class called ChatTest.
2. Add attributes:
   - test_id
   - question
   - expected_keyword
   - actual_answer
3. Create a method run():
   - If the expected keyword exists in the actual answer, return "PASS".
   - Otherwise, return "FAIL".
   - Make the comparison case-insensitive.
4. Create a method report() that returns a one-line report.
5. Create five ChatTest objects in a list.
6. Execute all tests using a loop.
7. Count total PASS and FAIL results.

Sample test data:

| Test ID | Question        | Expected keyword | Actual answer                       |
| ------- | --------------- | ---------------- | ----------------------------------- |
| GT01    | What is Python? | programming      | Python is a programming language    |
| GT02    | What is RAG?    | retrieval        | RAG uses document search            |
| GT03    | What is Java?   | object-oriented  | Java is an object-oriented language |
| GT04    | What is AI?     | intelligence     | AI simulates human intelligence     |
| GT05    | What is SQL?    | database         | SQL is used for database operations |

Expected output concept:

```
GT01 | PASS
GT02 | FAIL
GT03 | PASS
GT04 | PASS
GT05 | PASS

Total: 5
PASS: 4
FAIL: 1
```

---