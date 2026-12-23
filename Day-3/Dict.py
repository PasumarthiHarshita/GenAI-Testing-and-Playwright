tc = {
    "id": "TC-LOGIN-02",
    "expected": "Incorrect Password",
    "priority": 1
}

print(tc)
print(tc["id"])
tc["status"] = "PASS"
print(tc.keys())
print(tc.get("owner", "unassigned"))


tc1 = {
    "id": "TC-LOGIN-03",
    "mail": "harshita1@gmail.com",
    "username": "Harshita",
    "password": "1234",
    "retype_password": "1234"
}

print(tc1)
tc1["status"] = "OK"
print(tc1)

