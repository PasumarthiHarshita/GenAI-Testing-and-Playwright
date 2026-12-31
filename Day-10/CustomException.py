# Rules:
# Marks should be between 0 - 100
# Negative marks are invalid.
# Marks greater than 100 are invalid.

# 1. Create your own class of Exception
# 2. Inherit Parent Class - Exception 

class InvalidMarkError(Exception):
    pass

def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarkError("Marks should be between 0 and 100")
    print("Marks are valid")

for random in range(-10, 150, 20):
    try:
        print(f"Marks: {random}")
        validate_marks(random)
    except InvalidMarkError as e:
        print(f"Test Passed: {e}")
    else:
        print("Test Failed: Invalid marks did not raise an exception")
    finally:
        print("Test Execution Completed")