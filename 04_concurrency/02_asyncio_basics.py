"""
Asyncio: Coroutines and Event Loops
===================================

Topics Covered:
- `async` and `await` keywords
- `asyncio.run()`
- `asyncio.gather()` for concurrency
- Event loop basics

Asyncio:
--------
A library to write concurrent code using the async/await syntax.
It is used as a foundation for multiple Python asynchronous frameworks
that provide high-performance network and web-servers, database connection libraries,
distributed task queues, etc.

Key Concept:
Single-threaded cooperative multitasking. Tasks yield control back to the event loop
when waiting for I/O, allowing other tasks to run.
"""

import asyncio
import time


async def fetch_data(id, delay):
    print(f"Coroutine {id}: fetching data...")
    await asyncio.sleep(delay)  # Non-blocking sleep
    print(f"Coroutine {id}: done!")
    return {"id": id, "data": f"Sample Data {id}"}


async def main():
    print("--- Asyncio Basics ---")
    start = time.time()

    # Schedule three calls *concurrently*:
    # 1. fetch_data(1, 2) -> takes 2s
    # 2. fetch_data(2, 3) -> takes 3s
    # 3. fetch_data(3, 1) -> takes 1s

    print("Starting tasks...")
    results = await asyncio.gather(fetch_data(1, 2), fetch_data(2, 3), fetch_data(3, 1))

    end = time.time()
    print(f"\nAll done in {end - start:.2f}s")
    # Total time should be roughly equal to the longest delay (3s), not sum (6s)

    for res in results:
        print(res)


if __name__ == "__main__":
    asyncio.run(main())
