"""
Encapsulation and Abstraction
=============================

Topics Covered:
- Encapsulation (Public, Protected, Private)
- Abstraction (Abstract Base Classes)
- `abc` module

Encapsulation:
--------------
- `name`: Public
- `_name`: Protected (convention only, widely respected)
- `__name`: Private (name mangled to `_ClassName__name`)

Abstraction:
------------
ABCs prevent instantiation and force subclasses to implement specific methods.
"""

from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardProcessor(PaymentProcessor):
    def __init__(self):
        self._internal_status = "Ready"  # Protected
        self.__secret_key = "12345"  # Private (Mangled)

    def process_payment(self, amount):
        print(f"Processing ${amount} via Credit Card...")
        self._log_transaction()

    def _log_transaction(self):
        print("Log: Transaction complete")

    def verify_secret(self):
        return self.__secret_key == "12345"


def demonstrate_encapsulation():
    print("--- Encapsulation ---")
    cp = CreditCardProcessor()
    cp.process_payment(100)

    # Accessing protected (possible but discouraged)
    print(f"Internal Status: {cp._internal_status}")

    # Accessing private (fails directly)
    try:
        print(cp.__secret_key)
    except AttributeError:
        print("Cannot access __secret_key directly.")

    # Accessing via name mangling (possible but very discouraged)
    print(f"Mangled access: {cp._CreditCardProcessor__secret_key}")


def demonstrate_abstraction():
    print("\n--- Abstraction ---")
    try:
        # Cannot instantiate ABC
        pp = PaymentProcessor()
    except TypeError as e:
        print(f"ABC Error: {e}")


if __name__ == "__main__":
    demonstrate_encapsulation()
    demonstrate_abstraction()
