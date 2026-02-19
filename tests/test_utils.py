"""Tests for utils module"""

import pytest
from src.utils import greet, reverse_string, count_words, is_palindrome

def test_greet():
    assert greet("Alice") == "Hello, Alice!"
    assert greet("") == "Hello, stranger!"

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"

def test_count_words():
    assert count_words("hello world") == 2
    assert count_words("one") == 1
    assert count_words("") == 1

def test_is_palindrome():
    assert is_palindrome("racecar") == True
    assert is_palindrome("hello") == False
    assert is_palindrome("A man a plan a canal Panama") == True
