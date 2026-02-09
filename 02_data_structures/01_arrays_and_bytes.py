"""
Arrays vs Lists
===============

Topics Covered:
- `array` module
- Performance differences
- Type constraints

The `array` module defines an object type which can efficiently represent
an array of basic values: characters, integers, floating point numbers.
Arrays are sequence types and behave very much like lists, except that
the type of objects stored in them is constrained.
"""

import array
import sys
import time


def demonstrate_arrays():
    print("--- Python Lists vs array.array ---")

    # List of integers
    py_list = list(range(100000))

    # Array of signed integers ('i')
    c_array = array.array("i", py_list)

    print(f"List size (memory overhead): {sys.getsizeof(py_list)} bytes")
    print(f"Array size (compact C storage): {sys.getsizeof(c_array)} bytes")
    # Arrays are much more compact for large sequences of same-type numbers

    print("\nType Constraint:")
    try:
        c_array.append(3.14)  # Error: float into int array
    except TypeError as e:
        print(f"Cannot append float to int array: {e}")


if __name__ == "__main__":
    demonstrate_arrays()
