
# 1. Print Numbers from 1 to 10

print("\nNumbers:", end=" ")

for i in range(1, 11):
    print(i, end=" ")


# 2. Count PASS Results

results_set = {"PASS", "FAIL", "PASS"}

count = 0

for i, value in enumerate(results_set):
    count += 1 if value == "PASS" else 0

print(f"\n\nPass Count: {count}\n")


# 3. Validate Ages

ages = {17, 18, 60, 61, 45}

for i, age in enumerate(ages):
    print(f"{age} is {'Valid' if age >= 18 and age <= 60 else 'Invalid'}")


# 4. Find High Priority Bugs

bugs = [
    {"id": "BUG-001", "priority": "High"},
    {"id": "BUG-005", "priority": "Low"},
    {"id": "BUG-013", "priority": "Low"},
    {"id": "BUG-012", "priority": "High"},
    {"id": "BUG-045", "priority": "High"},
    {"id": "BUG-003", "priority": "High"}
]

high_priority_bugs_ids = [
    bug["id"] for bug in bugs if bug["priority"] == "High"
]

print(high_priority_bugs_ids)


# 5. Calculate Accuracy

results = [True, False, True, True, False,
           True, True, True, False, False]

correct = results.count(True)
total = len(results)

accuracy = (correct / total) * 100

print(f"Correct: {correct}")
print(f"Total: {total}")
print(f"Accuracy: {accuracy}%")


