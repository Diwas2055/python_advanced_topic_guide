"""
Inheritance and Method Resolution Order (MRO)
=============================================

Topics Covered:
- Inheritance
- Multiple Inheritance
- Method Resolution Order (MRO)
- `super()`

MRO:
----
Python uses the C3 Linearization algorithm to determine the order in which
base classes are searched when looking for a method. This ensures that
a class always appears before its parents and that multiple inheritance
graphs are consistent.
"""


class A:
    def process(self):
        print("A process")


class B(A):
    def process(self):
        print("B process")
        super().process()


class C(A):
    def process(self):
        print("C process")
        super().process()


class D(B, C):
    def process(self):
        print("D process")
        super().process()


def demonstrate_mro():
    print("--- Method Resolution Order (MRO) ---")
    print(f"MRO for D: {[cls.__name__ for cls in D.mro()]}")

    # Expected: D -> B -> C -> A -> object
    # Why?
    # 1. D is first.
    # 2. B is listed before C in D(B, C).
    # 3. B inherits from A.
    # 4. C inherits from A.
    # 5. A is the common ancestor, so it comes last (before object).

    print("\nCalling D().process():")
    d = D()
    d.process()


if __name__ == "__main__":
    demonstrate_mro()
