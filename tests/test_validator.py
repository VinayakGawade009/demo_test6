"""Tests for validator module"""

import pytest
from src.validator import validate_email, validate_positive, validate_range, format_number

def test_validate_email():
    assert validate_email("test@example.com") == True
    assert validate_email("invalid-email") == False

def test_validate_positive():
    assert validate_positive(5) == True
    assert validate_positive(-3) == False
    assert validate_positive(0) == False

def test_validate_range():
    assert validate_range(5, 1, 10) == True
    assert validate_range(0, 1, 10) == False
    assert validate_range(15, 1, 10) == False

def test_format_number():
    assert format_number(42) == "Number: 42"
    assert format_number(0) == "Number: 0"
