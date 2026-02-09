"""
Metaclasses and Metaprogramming
===============================

Topics Covered:
- `type` as a constructor
- Custom Metaclasses
- Controlling class creation

Metaclasses:
------------
A metaclass is a class of a class. Like a class defines how an instance behaves,
a metaclass defines how a class behaves. The default metaclass in Python is `type`.
"""


def demonstrate_dynamic_class_creation():
    print("--- Dynamic Class Creation with type() ---")
    # type(name, bases, dict)
    MyDynamicClass = type(
        "MyDynamicClass", (object,), {"x": 10, "greet": lambda self: "Hello"}
    )

    obj = MyDynamicClass()
    print(f"Dynamic class x: {obj.x}")
    print(f"Dynamic class method: {obj.greet()}")


# --- Custom Metaclass ---
class SingletonMeta(type):
    """
    A metaclass that creates a Singleton base class when used.
    """

    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            print(f"Creating new instance of {cls.__name__}")
            cls._instances[cls] = super().__call__(*args, **kwargs)
        else:
            print(f"Returning existing instance of {cls.__name__}")
        return cls._instances[cls]


class Database(metaclass=SingletonMeta):
    def __init__(self):
        self.connected = True


def demonstrate_metaclass():
    print("\n--- Metaclass Singleton ---")
    d1 = Database()
    d2 = Database()

    print(f"Are d1 and d2 the same object? {d1 is d2}")


if __name__ == "__main__":
    demonstrate_dynamic_class_creation()
    demonstrate_metaclass()
