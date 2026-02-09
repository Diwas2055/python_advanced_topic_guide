"""
Iterators and Generators
========================

Topics Covered:
- Iterator Protocol (`__iter__`, `__next__`)
- Generators (`yield`)
- `yield from`
- Generator performance

Iterators:
----------
An object representing a stream of data.

Generators:
-----------
A simple way to create iterators using functions and the `yield` statement.
They save memory by yielding one item at a time instead of computing a whole list.
"""

import sys


# --- Custom Iterator ---
class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        num = self.current
        self.current -= 1
        return num


# --- Generator Function ---
def count_up_gen(limit):
    n = 0
    while n < limit:
        yield n
        n += 1


# --- Yield From ---
def sub_gen():
    yield "a"
    yield "b"


def delegating_gen():
    yield "start"
    yield from sub_gen()  # Delegates to sub_gen
    yield "end"


def demonstrate_iterators():
    print("--- Custom Iterator ---")
    c = CountDown(3)
    for x in c:
        print(x, end=" ")
    print()


def demonstrate_generators():
    print("\n--- Generators ---")
    gen = count_up_gen(1000000)
    print(f"Generator size (memory): {sys.getsizeof(gen)} bytes")
    # Small size regardless of limit

    print(f"First value: {next(gen)}")

    print("\n--- Yield From ---")
    for item in delegating_gen():
        print(item, end=" ")
    print()


if __name__ == "__main__":
    demonstrate_iterators()
    demonstrate_generators()
