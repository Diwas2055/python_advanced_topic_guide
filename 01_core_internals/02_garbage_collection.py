"""
Garbage Collection and Reference Cycles
=======================================

Topics Covered:
- Reference counting
- Circular references
- The `gc` module
- `del` statement

Python Memory Management:
-------------------------
Python uses reference counting as its primary memory management mechanism.
When an object's reference count drops to zero, it is immediately deallocated.

Circular References:
--------------------
Reference counting fails when objects reference each other (A -> B -> A).
The reference counts never reach zero. Python's Garbage Collector (GC) exists
specifically to find and collect these cyclic garbage objects.
"""

import gc
import ctypes
import sys


# We use this to get the memory address of an object to check if it still exists
def ref_count(address):
    return ctypes.c_long.from_address(address).value


class Node:
    def __init__(self, name):
        self.name = name
        self.child = None
        print(f"Node {self.name} created")

    def __repr__(self):
        return f"Node({self.name})"

    def __del__(self):
        print(f"Node {self.name} destroyed")


def demonstrate_circular_reference():
    print("\n--- Creating Circular Reference ---")
    node_a = Node("A")
    node_b = Node("B")

    # Create cycle
    node_a.child = node_b
    node_b.child = node_a

    print(
        f"Ref count A: {sys.getrefcount(node_a)}"
    )  # Generally higher than 1 due to function args

    # Get ID to check later
    id_a = id(node_a)
    id_b = id(node_b)

    # Delete references from current scope
    print("Deleting references...")
    del node_a
    del node_b

    print("References deleted. Cycle exists in memory (unreachable but not collected).")
    print("Forcing Garbage Collection...")

    # Force a collection
    collected = gc.collect()
    print(f"GC collected {collected} objects.")

    # Note: __del__ might be called now


if __name__ == "__main__":
    # Ensure GC is enabled
    gc.enable()

    demonstrate_circular_reference()

    # Inspecting GC stats
    print("\nGC Stats:")
    print(gc.get_stats())
