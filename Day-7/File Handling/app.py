"""
File Handling in python:

Handle JSON File: *.json
Python provide "json" module for JSON handling
Store - Dump, Read/Load - Load


{
    "key": "value"          # String, Number, Boolean, Array, Object, etc.. 
}

"""

import json

test_cases = {
    "ID": "1",
    "Title": "Verify Login Page",
    "Precondtions": "Open login form",
    "Steps": "Open website, Click on Login, Enter Details, Click Submit",
    "Expected Result": "Successful login",
    "Actual Result": "Wrong Password"
}

with open("test.json", "w") as file:
    json.dump(test_cases, file, indent=2)

print("Data Saved!")

with open("test.json", "r") as file:
    json_data = json.load(file)

print(json_data)

print(f"ID: {json_data["ID"]}")
print(f"Title: {json_data["Title"]}")
print(f"Precondtions: {json_data["Precondtions"]}")
print(f"Steps: {json_data["Steps"]}")
print(f"Expected Result: {json_data["Expected Result"]}")
print(f"Actual Result: {json_data["Actual Result"]}")


test_cases2 = [
    {
        "ID": "1",
        "Title": "Verify Login Page",
        "Precondtions": "Open login form",
        "Steps": "Open website, Click on Login, Enter Details, Click Submit",
        "Expected Result": "Successful login",
        "Actual Result": "Wrong Password"
    },
    {
        "ID": "2",
        "Title": "Verify Logout Page",
        "Precondtions": "Open logout form",
        "Steps": "Open website, Click on Logout, Enter Details, Click Submit",
        "Expected Result": "Successful logout",
        "Actual Result": "Wrong Password"
    },
]

with open("test2.json", "w") as file:
    json.dump(test_cases2, file, indent=2)

with open("test2.json", "r") as file:
    json_data2 = json.load(file)

print("\n", json_data2)
print(f"ID: {json_data2[0]['ID']}")
print(f"Title: {json_data2[0]['Title']}")
