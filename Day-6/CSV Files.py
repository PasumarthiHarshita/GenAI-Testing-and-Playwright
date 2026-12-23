import csv

with open(r"E:\GenAI Testing And Playwright\Day-6\results.csv", newline='', encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row.get("id"), row.get("status"))