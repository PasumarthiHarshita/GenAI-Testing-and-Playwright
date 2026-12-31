"""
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
"""

print("\n--- Challenge 1 ---")
class Bug:
    def __init__(self, bug_id, summary, severity, status):
        self.bug_id = bug_id
        self.summary = summary
        self.severity = severity
        self.status = "Open"  # Default status is "Open"

    def display_bug_details(self):
        print("\n| BUG ID | SUMMARY | SEVERITY | STATUS |")
        print(f"| {self.bug_id} | {self.summary} | {self.severity} | {self.status} |")
        
    def close_bug(self):
        self.status = "Closed"
        print("\n| BUG ID | SUMMARY | SEVERITY | STATUS |")
        print(f"| {self.bug_id} | {self.summary} | {self.severity} | {self.status} |")

bug1 = Bug(101, "Login button not working", "High", "Open")
bug2 = Bug(102, "Page crashes on submit", "Critical", "Open")
bug3 = Bug(103, "Typo in the homepage", "Low", "Open")
bug1.display_bug_details()
bug2.display_bug_details()
bug3.display_bug_details()
bug1.close_bug()
bug2.close_bug()
bug3.close_bug()


"""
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
"""
print("\n--- Challenge 2 ---")
class TestCase:
    def __init__(self, test_id, test_name, expected_result, actual_result):
        self.test_id = test_id
        self.test_name = test_name
        self.expected_result = expected_result
        self.actual_result = actual_result
    def run(self):
        if self.expected_result == self.actual_result:
            return "Test Passed"
        else:
            return "Test Failed"
    def report(self):
        print("\nTest Report")
        print(f"{self.test_id} | {self.test_name} | {self.expected_result} | {self.actual_result}")

test_cases = [
    {
        "test_id": 1,
        "test_name": "Login Functionality",
        "expected_result": "Success",
        "actual_result": "Success"
    },
    {
        "test_id": 2,
        "test_name": "Payment Gateway",
        "expected_result": "Success",
        "actual_result": "Failure"
    },
    {
        "test_id": 3,
        "test_name": "Search Feature",
        "expected_result": "Failure",
        "actual_result": "Failure"
    },
    {
        "test_id": 4,
        "test_name": "Profile Update",
        "expected_result": "Success",
        "actual_result": "Failure"
    },
    {
        "test_id": 5,
        "test_name": "Logout Functionality",
        "expected_result": "Failure",
        "actual_result": "Success"
    }
]

passed = 0
failed = 0

for test_case in test_cases:
    test = TestCase(test_case["test_id"], test_case["test_name"], test_case["expected_result"], test_case["actual_result"])

    test.report()

    if test.run() == "Test Passed":
        passed += 1
    else:
        failed += 1

print(f"\nTotal: {len(test_cases)}")
print(f"PASS: {passed}")
print(f"FAIL: {failed}")


"""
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
"""

print("\n--- Challenge 3 ---")
class APITest:
    def __init__(self, test_id, endpoint, expected_status, actual_status):
        self.test_id = test_id
        self.endpoint = endpoint
        self.expected_status = expected_status
        self.actual_status = actual_status

    def run(self):
        if self.expected_status == self.actual_status:
            return "PASS"
        else:
            return "FAIL"
    def is_successful(self):
        if self.actual_status >= 200 and self.actual_status <= 299:
            return True
        else:
            return False
    def report(self):
        print(f"| {self.test_id} | {self.endpoint} | {self.expected_status} | {self.actual_status} |")

test_cases = [
        {
            "test_id": "API-01",
            "endpoint": "/students",
            "expected_status": 200,
            "actual_status": 200
        },
        {
            "test_id": "API-02",
            "endpoint": "/students/10",
            "expected_status": 200,
            "actual_status": 404
        },
        {
            "test_id": "API-03",
            "endpoint": "/login",
            "expected_status": 401,
            "actual_status": 401
        }, 
        {
            "test_id": "API-04",
            "endpoint": "/register",
            "expected_status": 201,
            "actual_status": 201
        }
]

for test_case in test_cases:
    test_case_exe = APITest(test_case["test_id"], test_case["endpoint"], test_case["expected_status"], test_case["actual_status"])
    print(f"Test Status: {test_case_exe.run()}")
    print(f"Test Success: {test_case_exe.is_successful()}")
    test_case_exe.report()
print()
for test_case in test_cases:
    test_case_exe = APITest(test_case["test_id"], test_case["endpoint"], test_case["expected_status"], test_case["actual_status"])
    test_case_exe.report()

"""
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
"""

print("\n--- Challenge 4 ---")
class ChatTest:
    def __init__(self, test_id, question, expected_keyword, actual_answer):
        self.test_id = test_id
        self.question = question
        self.expected_keyword = expected_keyword
        self.actual_answer = actual_answer

    def run(self):
        if self.expected_keyword.lower() in self.actual_answer.lower():
            return "PASS"
        else:
            return "FAIL"

    def report(self):
        return f"{self.test_id} | {self.run()}"


test_cases = [
    ChatTest("GT01", "What is Python?", "programming", "Python is a programming language"),

    ChatTest("GT02", "What is RAG?", "retrieval", "RAG uses document search"),

    ChatTest("GT03", "What is Java?", "object-oriented", "Java is an object-oriented language"),

    ChatTest("GT04", "What is AI?", "intelligence", "AI simulates human intelligence"),

    ChatTest("GT05", "What is SQL?", "database", "SQL is used for database operations")
]

passed = 0
failed = 0

for test_case in test_cases:
    print(test_case.report())

    if test_case.run() == "PASS":
        passed += 1
    else:
        failed += 1

print(f"\nTotal: {len(test_cases)}")
print(f"PASS: {passed}")
print(f"FAIL: {failed}")