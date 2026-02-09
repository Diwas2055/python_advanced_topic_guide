"""
Functional Programming Tools
============================

Topics Covered:
- `map`, `filter`, `reduce`
- `operator` module (`itemgetter`, `attrgetter`)
- `functools` (`partial`)
- Walrus operator (`:=`)

Functional Style:
-----------------
Programming style that treats computation as the evaluation of mathematical functions
and avoids changing-state and mutable data.
"""

from functools import reduce, partial
import operator


class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def __repr__(self):
        return f"User({self.name})"


def demonstrate_map_filter_reduce():
    print("--- Map, Filter, Reduce ---")
    nums = [1, 2, 3, 4, 5]

    # Map: Apply function to all
    squared = list(map(lambda x: x**2, nums))
    print(f"Squared: {squared}")

    # Filter: Keep if predicate true
    evens = list(filter(lambda x: x % 2 == 0, nums))
    print(f"Evens: {evens}")

    # Reduce: Accumulate result
    total = reduce(lambda acc, x: acc + x, nums)
    print(f"Sum: {total}")


def demonstrate_operator_tools():
    print("\n--- Operator Module ---")
    users = [User(3, "Charlie"), User(1, "Alice"), User(2, "Bob")]

    # Sort by attribute 'id'
    users.sort(key=operator.attrgetter("id"))
    print(f"Sorted by ID: {users}")

    # Sort by attribute 'name'
    users.sort(key=operator.attrgetter("name"))
    print(f"Sorted by Name: {users}")


def demonstrate_functools():
    print("\n--- Functools Partial ---")

    def power(base, exponent):
        return base**exponent

    # Create a new function with base fixed to 2
    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)

    print(f"Square(4): {square(4)}")
    print(f"Cube(4): {cube(4)}")


def demonstrate_walrus():
    print("\n--- Walrus Operator (:=) ---")
    # Assigns value to variable as part of an expression
    data = ["a", "b", "c"]
    while (n := len(data)) > 0:
        print(f"Popping from list of size {n}")
        data.pop()


if __name__ == "__main__":
    demonstrate_map_filter_reduce()
    demonstrate_operator_tools()
    demonstrate_functools()
    demonstrate_walrus()
