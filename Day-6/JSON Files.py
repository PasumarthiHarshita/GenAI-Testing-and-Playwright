import json

prompts = [{
    "id": "P-01", "type": "zero-shot", "text": "Write login test cases"
}]

with open("prompts.json", "w") as file:
    json.dump(prompts, file, indent=4)

with open("prompts.json") as file:
    data = json.load(file)

print(data)
print(data[0]["type"], len(data))