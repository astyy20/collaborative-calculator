"""
Collaborative Calculator Project
Basic arithmetic operations - Version 1.0
"""

def add(a, b):
    """Add two numbers and return result"""
    print(f"Adding {a} + {b}")
    return a + b

def subtract(a, b):
    """Subtract two numbers and return result"""
    print(f"Subtracting {a} - {b}")
    return a - b

def multiply(a, b):
    """Multiply two numbers and return result"""
    print(f"Multiplying {a} * {b}")
    return a * b

def divide(a, b):
    """Divide two numbers with error handling"""
    print(f"Dividing {a} / {b}")
    if b == 0:
        raise ValueError("Error: Cannot divide by zero!")
    return a / b

# Test the functions
if __name__ == "__main__":
    print("=== Collaborative Calculator ===")
    result = add(10, 5)
    print(f"Result: {result}\\n")
