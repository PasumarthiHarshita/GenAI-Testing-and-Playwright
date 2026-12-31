""" Exception: Exception is an error that occurs during the execution of a program. It disrupts the normal flow of the program's instructions. In Python, exceptions are raised when errors occur at runtime, and they can be handled using try-except blocks.
Examples: Exception, ValueError, ZeroDivisionError, IndexError, KeyError, FileNotFoundError, etc.

Exception Handling: Exception handling is a mechanism that allows developers to handle runtime errors gracefully without crashing the program. In Python, this is done using try-except blocks, where the code that may raise an exception is placed inside the try block, and the handling of the exception is done in the except block.

try: It is used to wrap the code that may raise an exception. If an exception occurs, the control is transferred to the except block.

except: It is used to catch and handle exceptions that occur in the try block. You can specify the type of exception you want to catch, or use a generic except block to catch all exceptions.

else: It is an optional block that can be used after the except block. It is executed if no exceptions are raised in the try block.

finally: It is an optional block that can be used after the else block. It is executed regardless of whether an exception occurred or not. It is typically used for cleanup actions, such as closing files or releasing resources.
"""

try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    result = a / b
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
else:
    print(f"The result of {a} divided by {b} is: {result}")
finally:
    print("Execution completed.")    