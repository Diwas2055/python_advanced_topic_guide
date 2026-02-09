"""
Testing with Pytest
===================

Topics Covered:
- `pytest` basics
- Fixtures (`@pytest.fixture`)
- Setup and Teardown
- Parameterized testing (`@pytest.mark.parametrize`)
- Dependency Injection via fixtures

Pytest:
-------
A mature full-featured Python testing tool that makes it easy to write small tests,
yet scales to support complex functional testing.

Run this file with: `pytest 01_pytest_example.py`
"""

import pytest


# --- Code to be tested ---
def add(x, y):
    return x + y


def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y


class DatabaseConnection:
    def __init__(self):
        self.connected = False

    def connect(self):
        self.connected = True
        return "Connected"

    def disconnect(self):
        self.connected = False


# --- Fixtures ---
# Fixtures provide a fixed baseline upon which tests can reliably and repeatedly execute.
@pytest.fixture
def db():
    print("\n[Setup] Connecting to DB...")
    db = DatabaseConnection()
    db.connect()
    yield db  # Provide the fixture object
    print("\n[Teardown] Disconnecting DB...")
    db.disconnect()


# --- Tests ---


def test_add_simple():
    assert add(2, 3) == 5


# Using the fixture
def test_db_connection(db):
    assert db.connected == True


# Parameterized testing
@pytest.mark.parametrize(
    "input_a, input_b, expected", [(1, 2, 3), (5, 5, 10), (10, -2, 8), (0, 0, 0)]
)
def test_add_parametrized(input_a, input_b, expected):
    assert add(input_a, input_b) == expected


def test_divide_exception():
    with pytest.raises(ValueError):
        divide(10, 0)
