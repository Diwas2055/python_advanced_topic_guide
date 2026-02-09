"""
Dataclasses
===========

Topics Covered:
- `dataclasses` module
- Default values and `field`
- `__post_init__`
- Immutability (`frozen=True`)

Dataclasses:
------------
A code generator for classes. It automatically adds `__init__`, `__repr__`,
`__eq__`, etc., based on type annotations.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass(order=True)
class Product:
    # Sort index is hidden from repr but used for comparison
    sort_index: int = field(init=False, repr=False)

    name: str
    price: float
    tags: List[str] = field(default_factory=list)

    def __post_init__(self):
        # Set sort_index based on price
        self.sort_index = int(self.price)


@dataclass(frozen=True)
class ImmutablePoint:
    x: int
    y: int


def demonstrate_dataclasses():
    print("--- Dataclasses ---")
    p1 = Product("Laptop", 1200.00, ["tech", "computer"])
    p2 = Product("Mouse", 25.00)

    print(f"Product 1: {p1}")
    print(f"Product 2: {p2}")

    print(f"Is p1 > p2? {p1 > p2}")  # Uses sort_index (price)

    print("\n--- Immutable Dataclass ---")
    pt = ImmutablePoint(10, 20)
    print(f"Point: {pt}")

    try:
        pt.x = 5
    except FrozenInstanceError as e:  # type: ignore
        print(f"Error modifying frozen dataclass: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    demonstrate_dataclasses()
