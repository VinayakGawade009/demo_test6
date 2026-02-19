"""Calculator module with intentional bugs for testing"""

def add(a, b):  # Missing colon - SYNTAX ERROR
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")  # Missing colon - SYNTAX ERROR
    return a / b

def power(a, b):
    return a ** b