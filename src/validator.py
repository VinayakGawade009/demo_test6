"""Validator module with intentional bugs"""

import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_positive(num):
    return num > 0

def validate_range(num, min_val, max_val):
    return min_val <= num <= max_val

def format_number(num):
    # TYPE ERROR - trying to concatenate string and int
    return "Number: " + str(num)