"""
Context Managers
================

Topics Covered:
- The `with` statement
- `__enter__` and `__exit__`
- `contextlib` module
- Nesting context managers

Context Managers:
-----------------
Allow you to allocate and release resources precisely when you want to.
The most widely used example is the `with` statement, often used when opening files.
"""

from contextlib import contextmanager


# --- Class-based Context Manager ---
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        print(f"Opening file {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Closing file {self.filename}")
        if self.file:
            self.file.close()
        # Return True to suppress exception if one occurred
        if exc_type:
            print(f"An exception occurred: {exc_value}")
        return False


# --- Generator-based Context Manager ---
@contextmanager
def simple_timer():
    import time

    start = time.time()
    print("Timer started")
    try:
        yield
    finally:
        end = time.time()
        print(f"Timer stopped. Duration: {end - start:.4f}s")


def demonstrate_context_managers():
    print("--- Custom Context Manager (Class) ---")
    # Using 'w' mode will create the file
    try:
        with FileManager("test_file.txt", "w") as f:
            f.write("Hello World")
            # raise ValueError("Oops") # Uncomment to test exception handling
    except ValueError:
        pass

    print("\n--- Custom Context Manager (Generator) ---")
    with simple_timer():
        # Simulate work
        import time

        time.sleep(0.1)

    # Cleanup
    import os

    if os.path.exists("test_file.txt"):
        os.remove("test_file.txt")


if __name__ == "__main__":
    demonstrate_context_managers()
