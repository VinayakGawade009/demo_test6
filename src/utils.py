"""Utility functions with intentional bugs"""

def greet(name):
    if name:
        return f"Hello, {name}!"
    else:
        return "Hello, stranger!"  # INDENTATION ERROR - should be indented

def reverse_string(s):
    return s[::-1]

def count_words(text):
    return len(text.split())

def is_palindrome(s):
    clean = s.lower().replace(" ", "")
    return clean == clean[::-1]  # INDENTATION ERROR - extra indent