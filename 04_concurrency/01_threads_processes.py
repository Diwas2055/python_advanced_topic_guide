"""
Multithreading and Multiprocessing
==================================

Topics Covered:
- `threading` module
- `multiprocessing` module
- Race conditions (simulated)
- Shared memory (Value, Array)
- Locks

Multithreading:
---------------
Best for I/O-bound tasks. Threads share the same memory space.

Multiprocessing:
----------------
Best for CPU-bound tasks. Processes have separate memory spaces.
Requires IPC (Inter-Process Communication) to share data.
"""

import threading
import multiprocessing
import time
import os

# --- Multithreading with Race Condition ---
counter = 0
lock = threading.Lock()


def increment_counter(n):
    global counter
    for _ in range(n):
        # Race condition without lock:
        # read counter, add 1, write counter
        # Context switch can happen in between
        with lock:
            counter += 1


def demonstrate_threading():
    global counter
    print("--- Threading & Race Conditions ---")
    counter = 0
    t1 = threading.Thread(target=increment_counter, args=(100000,))
    t2 = threading.Thread(target=increment_counter, args=(100000,))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    print(f"Final counter (with lock): {counter}")


# --- Multiprocessing & Shared Memory ---
def square_numbers(numbers, result, v):
    v.value = 3.14
    for i, n in enumerate(numbers):
        result[i] = n * n
    print(f"Process {os.getpid()}: computed squares")


def demonstrate_multiprocessing():
    print("\n--- Multiprocessing & Shared Memory ---")
    numbers = [1, 2, 3, 4]

    # Shared memory objects
    # 'i' = integer, 'd' = double
    result_array = multiprocessing.Array("i", 4)
    v = multiprocessing.Value("d", 0.0)

    p = multiprocessing.Process(target=square_numbers, args=(numbers, result_array, v))
    p.start()
    p.join()

    print(f"Shared Array: {result_array[:]}")
    print(f"Shared Value: {v.value}")


if __name__ == "__main__":
    demonstrate_threading()
    demonstrate_multiprocessing()
