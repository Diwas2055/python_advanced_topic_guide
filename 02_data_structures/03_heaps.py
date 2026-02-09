"""
Heaps (Priority Queues)
=======================

Topics Covered:
- `heapq` module
- Min-heap property
- nlargest / nsmallest

`heapq` provides an implementation of the heap queue algorithm, also known as
the priority queue algorithm. Python's heaps are min-heaps.
"""

import heapq
import random


def demonstrate_heap():
    print("--- heapq Usage ---")
    data = [random.randint(1, 100) for _ in range(10)]
    print(f"Original data: {data}")

    # Transform list into a heap in-place O(N)
    heapq.heapify(data)
    print(f"Heapified: {data}")
    # Note: data[0] is always the smallest element

    print(f"Pop smallest: {heapq.heappop(data)}")
    print(f"New smallest: {data[0]}")

    heapq.heappush(data, 5)
    print(f"After pushing 5, smallest: {data[0]}")

    # nlargest / nsmallest
    large = heapq.nlargest(3, data)
    print(f"3 Largest: {large}")


if __name__ == "__main__":
    demonstrate_heap()
