def test_division(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Test Passed: Division by zero")
    else:
        print("Test Failed: Division by zero did not raise an exception")
    finally:
        print("Test Execution Completed")

test_division(10, 0)