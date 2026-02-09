"""
The Collections Module
======================

Topics Covered:
- deque (Double-ended queue)
- namedtuple
- Counter
- defaultdict
- ChainMap (bonus)

`collections` provides specialized container datatypes providing alternatives
to Python's general purpose built-in containers, dict, list, set, and tuple.
"""

from collections import deque, namedtuple, Counter, defaultdict, ChainMap


def demonstrate_deque():
    print("--- deque (O(1) appends/pops from both ends) ---")
    d = deque(["a", "b", "c"])
    d.append("d")
    d.appendleft("z")
    print(f"Deque: {d}")
    d.rotate(1)
    print(f"Rotated: {d}")


def demonstrate_namedtuple():
    print("\n--- namedtuple ---")
    Point = namedtuple("Point", ["x", "y"])
    p = Point(11, y=22)
    print(f"Point: {p.x}, {p.y}")
    # p.x = 10 # AttributeError: immutable


def demonstrate_counter():
    print("\n--- Counter ---")
    c = Counter("gallahad")
    print(f"Counts: {c}")
    print(f"Most common: {c.most_common(1)}")


def demonstrate_defaultdict():
    print("\n--- defaultdict ---")
    # Default factory is list
    dd = defaultdict(list)
    dd["dogs"].append("Rufus")
    dd["dogs"].append("Spike")
    print(f"Dict: {dict(dd)}")
    print(f"Accessing missing key returns default: {dd['cats']}")


if __name__ == "__main__":
    demonstrate_deque()
    demonstrate_namedtuple()
    demonstrate_counter()
    demonstrate_defaultdict()
