"""
Weak References
===============

Topics Covered:
- weakref module
- WeakKeyDictionary
- WeakValueDictionary

Weak References:
----------------
A weak reference to an object does not increase its reference count.
If the only remaining references to a referent are weak references,
garbage collection is free to destroy the referent and reuse its memory.

Use Cases:
----------
- Caching/Memoization (preventing cache from keeping objects alive forever)
- Associating data with an object without owning it (WeakKeyDictionary)
"""

import weakref
import gc


class HeavyObject:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"HeavyObject({self.name})"

    def __del__(self):
        print(f"HeavyObject({self.name}) is being deleted")


def demonstrate_weakref():
    print("--- Basic Weak Reference ---")
    obj = HeavyObject("Master")

    # Create a weak reference
    r = weakref.ref(obj)

    print(f"Object is alive: {r()}")

    print("Deleting strong reference...")
    del obj
    print(f"Object is alive via weakref: {r()}")
    # It usually returns None after the object is collected


def demonstrate_weak_collections():
    print("\n--- WeakValueDictionary ---")
    # Useful for caching: if the object is used elsewhere, it stays in dict.
    # If not used elsewhere, it drops from dict.

    cache = weakref.WeakValueDictionary()

    obj1 = HeavyObject("One")
    obj2 = HeavyObject("Two")

    cache["one"] = obj1
    cache["two"] = obj2

    print(f"Cache keys before: {list(cache.keys())}")

    print("Deleting 'obj2' strong reference...")
    del obj2
    gc.collect()  # Force collection to ensure immediate effect

    print(f"Cache keys after: {list(cache.keys())}")
    # 'two' should be gone


def demonstrate_weak_key_dict():
    print("\n--- WeakKeyDictionary ---")
    # Useful for associating extra data with an object you don't own,
    # without keeping that object alive.

    extras = weakref.WeakKeyDictionary()

    class Context:
        pass

    ctx = Context()
    extras[ctx] = "Some metadata"

    print(f"Extras has data: {list(extras.values())}")

    del ctx
    gc.collect()

    print(f"Extras has data after delete: {list(extras.values())}")


if __name__ == "__main__":
    demonstrate_weakref()
    demonstrate_weak_collections()
    demonstrate_weak_key_dict()
