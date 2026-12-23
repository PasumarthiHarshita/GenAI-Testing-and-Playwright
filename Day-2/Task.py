# 1
str1 = "Cart Total Wrong"
print(str1.strip().upper())

# 2
str2 = "BUG-2026-0457"
print(str2[0:3])


# 3
results = ["Pass", "Fail", "Pass", "Pass", "Pass", "Fail"]
print(f"Pass Count: {results.count("Pass")}")
print(f"Fail Count: {results.count("Fail")}")

print(f"Pass Percentage: {results.count("Pass") / len(results) * 100}")
print(f"Fail Percentage: {results.count("Fail") / len(results) * 100}")

# 4
str3 = "Fees are due on 10 January"
status = "PASS" if "10 January" in str3 else "FAIL"
print(f"\"Fees are due on 10 January\" contains \"10 January\" or not: {status}")

# 5
str4 = "REQ-03,REQ-04,REQ-05"
requests = str4.split(",")
for i, req in enumerate(requests):
    print(i + 1, req)
