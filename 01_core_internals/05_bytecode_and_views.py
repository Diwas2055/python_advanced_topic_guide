"""
Bytes, MemoryViews, and Bytecode
================================

Topics Covered:
- bytes vs bytearray
- memoryview
- dis module (Disassembler)

Bytes & Bytearray:
------------------
- `bytes`: Immutable sequence of integers (0-255).
- `bytearray`: Mutable sequence of integers.

MemoryView:
-----------
Allows Python code to access the internal data of an object that supports the
buffer protocol (like bytes or bytearray) without copying.
Great for zero-copy operations on large data.

Bytecode & dis:
---------------
Python compiles source code to bytecode. The `dis` module allows us to
inspect these low-level instructions.
"""

import dis
import time


def demonstrate_bytes_vs_bytearray():
    print("--- Bytes vs Bytearray ---")
    b_imm = b"Hello"
    b_mut = bytearray(b"Hello")

    print(f"Bytes: {b_imm}")
    try:
        b_imm[0] = 104  # 'h'
    except TypeError as e:
        print(f"Bytes are immutable: {e}")

    b_mut[0] = 104
    print(f"Bytearray modified: {b_mut}")


def demonstrate_memoryview():
    print("\n--- MemoryView (Zero-copy) ---")
    data = bytearray(b"X" * 1000000)

    start = time.time()
    # Slicing bytearray copies data
    slice_copy = data[5000:10000]
    print(f"Copy slice time: {time.time() - start:.6f}s")

    start = time.time()
    # Memoryview slicing does NOT copy
    mv = memoryview(data)
    mv_slice = mv[5000:10000]
    print(f"Memoryview slice time: {time.time() - start:.6f}s")

    # Modifying the view modifies the original buffer
    mv_slice[0] = 65  # 'A'
    print(f"Original data modified via view: {data[5000] == 65}")


def example_function(x, y):
    return x + y


def demonstrate_dis():
    print("\n--- Bytecode Disassembly ---")
    print(f"Disassembling {example_function.__name__}:")
    dis.dis(example_function)

    # Explanation of typical output:
    # LOAD_FAST: Load local variable onto stack
    # BINARY_OP: Perform operation (add)
    # RETURN_VALUE: Return top of stack


if __name__ == "__main__":
    demonstrate_bytes_vs_bytearray()
    demonstrate_memoryview()
    demonstrate_dis()
