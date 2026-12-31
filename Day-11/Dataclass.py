from dataclasses import dataclass

print("\nTask 1")
@dataclass
class Bug:
    bug_id: int
    bug_summary: str
    bug_severity: str

bug = Bug(1, "Login button not working", "High")
print(bug)

print("\nTask 2")
@dataclass
class TestCase:
    test_id: int
    test_title: str
    expected: str
    actual: str
    status: str

test_cases = [
    TestCase(1, "Search Filter", "Success", "Success", "PASS"),
    TestCase(2, "Payment failure", "Success", "Failure", "FAIL"),
    TestCase(3, "Duplicate email handling", "Success", "Success", "PASS")
]

for test_case in test_cases:
    print(test_case)