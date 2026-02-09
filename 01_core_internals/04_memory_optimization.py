"""
Memory Optimization
===================

Topics Covered:
- __slots__
- sys.getsizeof()
- memory_profiler (concept)

__slots__:
----------
By default, Python objects store instance attributes in a dictionary `__dict__`.
This consumes significant memory. `__slots__` tells Python to allocate space
for a fixed set of attributes, avoiding the creation of `__dict__`.

sys.getsizeof:
--------------
Returns the size of an object in bytes. Note that it is shallow for containers
(doesn't count the size of contents recursively usually).
"""

import sys
import timeit


class RegularClass:
    def __init__(self, name, value):
        self.name = name
        self.value = value


class SlottedClass:
    __slots__ = ["name", "value"]

    def __init__(self, name, value):
        self.name = name
        self.value = value


def compare_memory():
    print("--- Memory Usage Comparison ---")

    reg = RegularClass("test", 123)
    slotted = SlottedClass("test", 123)

    # Note: getsizeof does not return the full deep size, but shows the object overhead
    size_reg = sys.getsizeof(reg) + sys.getsizeof(reg.__dict__)
    size_slotted = sys.getsizeof(slotted)

    print(f"Regular Class (obj + dict): ~{size_reg} bytes")
    print(f"Slotted Class: {size_slotted} bytes")

    try:
        slotted.new_attr = 1
    except AttributeError:
        print(
            "Slotted classes prevent adding new attributes (optimization side-effect)."
        )


def measure_instantiation_speed():
    print("\n--- Instantiation Speed ---")
    n = 1000000

    t_reg = timeit.timeit(lambda: RegularClass("a", 1), number=n)
    t_slot = timeit.timeit(lambda: SlottedClass("a", 1), number=n)

    print(f"Regular creation {n} times: {t_reg:.4f}s")
    print(f"Slotted creation {n} times: {t_slot:.4f}s")


if __name__ == "__main__":
    compare_memory()
    measure_instantiation_speed()
