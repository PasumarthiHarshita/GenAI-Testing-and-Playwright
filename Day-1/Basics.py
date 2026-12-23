num1 = int(input("\nEnter Number 1: "))
num2 = int(input("Enter Number 2: "))

if num1 < 0 or num2 < 0:
    # exit()
    print("Only Positive Numbers Are Accepted.")
else:
    operation = input("Enter Operation You Want To Perform(addition, subtraction, multiplication, division, modulo): ").lower()

    if operation == "addition":
        print(f"\nAddition of {num1} & {num2}: {num1 + num2}")
    elif operation == "subtraction":
        print(f"\nSubtraction of {num1} & {num2}: {num1 - num2}")
    elif operation == "multiplication":
        print(f"\nMultiplication of {num1} & {num2}: {num1 * num2}\n")
    elif operation == "division":
        print(f"\nDivision of {num1} & {num2}: {num1 / num2}\n")
    elif operation == "modulo":
        print(f"\nModulo of {num1} & {num2}: {num1 % num2}\n")
    else:
        print("Invalid Operation.")


# Number Series

num1 = int(input("\nEnter Number 1: "))
num2 = int(input("Enter Number 2: "))
print("Number Series: ", end = " ")
for i in range(num1, num2 + 1):
    print(i, end = " ")