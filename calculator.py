# SCIENTIFIC OPERATIONS - Add after existing functions

def power(base, exponent):
    """
    Calculate base raised to power of exponent
    Returns: base^exponent
    """
    print(f"Calculating {base}^{exponent}")
    result = base ** exponent
    print(f"Power result: {result}")
    return result

def square_root(number):
    """
    Calculate square root of a number
    Returns: sqrt(number)
    """
    if number < 0:
        raise ValueError("Error: Cannot calculate square root of negative number")
    print(f"Calculating square root of {number}")
    result = number ** 0.5
    print(f"Square root result: {result}")
    return result

def factorial(n):
    """
    Calculate factorial of a number
    Returns: n!
    """
    if n < 0:
        raise ValueError("Error: Factorial not defined for negative numbers")
    if n == 0:
        return 1
    print(f"Calculating factorial of {n}")
    result = 1
    for i in range(1, n + 1):
        result *= i
    print(f"Factorial result: {result}")
    return result

# Update main test block
if __name__ == "__main__":
    print("=== Collaborative Calculator ===")

    # Test basic operations
    print("\\n--- Basic Operations ---")
    result = add(10, 5)
    print(f"Addition result: {result}")

    # Test scientific operations
    print("\\n--- Scientific Operations ---")
    result = power(2, 3)
    print(f"Power result: {result}")

    result = square_root(25)
    print(f"Square root result: {result}")

    result = factorial(5)
    print(f"Factorial result: {result}")
