"""
Advanced Comprehensions
=======================

Topics Covered:
- List comprehensions
- Dictionary comprehensions
- Set comprehensions
- Generator expressions (brief intro)
- Nested comprehensions

Comprehensions provide a concise way to create lists/dicts/sets.
"""


def demonstrate_comprehensions():
    print("--- Advanced List Comprehensions ---")

    # Conditional logic
    evens = [x for x in range(10) if x % 2 == 0]
    print(f"Evens: {evens}")

    # If-Else logic
    labels = ["Even" if x % 2 == 0 else "Odd" for x in range(5)]
    print(f"Labels: {labels}")

    print("\n--- Nested Comprehensions ---")
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    # Flatten matrix
    flat = [num for row in matrix for num in row]
    print(f"Flattened: {flat}")

    # Transpose matrix
    transposed = [[row[i] for row in matrix] for i in range(3)]
    print(f"Transposed: {transposed}")

    print("\n--- Dict and Set Comprehensions ---")
    squared_dict = {x: x**2 for x in range(5)}
    print(f"Dict: {squared_dict}")

    unique_lengths = {len(w) for w in ["apple", "banana", "pear", "apple"]}
    print(f"Set of lengths: {unique_lengths}")


if __name__ == "__main__":
    demonstrate_comprehensions()
