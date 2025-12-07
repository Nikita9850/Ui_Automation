# utilities/logic_handler.py
def validate_title(actual, expected):
    if actual == expected:
        print("✅ TEST PASSED")
        return "test_passed"
    else:
        print("❌ TEST FAILED")
        print(f"Expected: {expected}")
        print(f"Actual  : {actual}")
        return "test_failed"
