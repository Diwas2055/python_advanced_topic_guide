"""
CPython and the Global Interpreter Lock (GIL)
==============================================

Topics Covered:
- CPython implementation details
- The Global Interpreter Lock (GIL)
- Impact on CPU-bound vs I/O-bound tasks

CPython:
--------
CPython is the reference implementation of Python, written in C. It compiles Python code
into bytecode, which is then interpreted by the CPython virtual machine.

The GIL (Global Interpreter Lock):
----------------------------------
The GIL is a mutex that protects access to Python objects, preventing multiple threads
from executing Python bytecodes at once. This mechanism is necessary because CPython's
memory management is not thread-safe.

Implications:
1.  Single-core performance: Python threads cannot run in parallel on multiple CPU cores
    for CPU-bound tasks.
2.  I/O-bound tasks: The GIL is released during I/O operations (e.g., reading files,
    network requests), allowing other threads to run. Thus, multithreading works well
    for I/O-bound programs.
"""

import threading
import time
import sys


def cpu_bound_task(n):
    """A task that burns CPU cycles."""
    while n > 0:
        n -= 1


def io_bound_task(n):
    """A task that simulates I/O (sleeping)."""
    time.sleep(n)


def measure_time(func, *args):
    start = time.time()
    func(*args)
    end = time.time()
    return end - start


def run_threaded(target, args, n_threads=2):
    threads = []
    for _ in range(n_threads):
        t = threading.Thread(target=target, args=args)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


if __name__ == "__main__":
    print(f"Python Implementation: {sys.implementation.name}")
    print(f"Version: {sys.version}\n")

    COUNT = 50000000

    print("--- GIL Impact on CPU-bound tasks ---")
    start = time.time()
    cpu_bound_task(COUNT)
    print(f"Single thread CPU-bound: {time.time() - start:.4f}s")

    start = time.time()
    # Splitting work across 2 threads
    run_threaded(cpu_bound_task, (COUNT // 2,), n_threads=2)
    print(f"Two threads CPU-bound (split work): {time.time() - start:.4f}s")
    print("(Note: Often slower or equal to single thread due to GIL overhead)\n")

    print("--- GIL Impact on I/O-bound tasks ---")
    start = time.time()
    io_bound_task(1)
    io_bound_task(1)
    print(f"Sequential I/O (1s + 1s): {time.time() - start:.4f}s")

    start = time.time()
    run_threaded(io_bound_task, (1,), n_threads=2)
    print(f"Threaded I/O (concurrent): {time.time() - start:.4f}s")
    print("(Note: Faster because GIL is released during sleep/IO)")
