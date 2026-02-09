"""
Decorators and Methods
======================

Topics Covered:
- `staticmethod`
- `classmethod`
- Advanced Decorators (wraps, arguments)

Static vs Class Methods:
------------------------
- `@staticmethod`: No `self` or `cls` argument. Just a function inside a namespace.
- `@classmethod`: Receives `cls` as first argument. Can access class state/constructors.
"""

import functools
import time


# --- Advanced Decorator ---
def timer(func):
    """A decorator that prints how long a function took to run."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"[{func.__name__}] took {end - start:.4f}s")
        return result

    return wrapper


# --- Decorator with Arguments ---
def repeat(times):
    def decorator_repeat(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator_repeat


class DateUtil:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    @classmethod
    def from_string(cls, date_str):
        """Alternative constructor."""
        d, m, y = map(int, date_str.split("-"))
        return cls(d, m, y)

    @staticmethod
    def is_valid_year(year):
        """Utility method, independent of instance."""
        return 1900 <= year <= 3000

    @timer
    def heavy_computation(self):
        time.sleep(0.1)
        print("Computation done.")


def demonstrate_methods():
    print("--- Static and Class Methods ---")
    # Using class method
    d = DateUtil.from_string("12-05-2023")
    print(f"Created date: {d.year}-{d.month}-{d.day}")

    # Using static method
    print(f"Is 2025 valid? {DateUtil.is_valid_year(2025)}")

    print("\n--- Decorators ---")
    d.heavy_computation()


if __name__ == "__main__":
    demonstrate_methods()
