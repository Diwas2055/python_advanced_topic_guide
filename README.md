# Python Advanced Topics Guide

This repository contains a comprehensive guide to 50+ advanced Python topics, organized by category. Each script is self-contained and demonstrates specific concepts with working code and detailed comments.

## Table of Contents

### 01. Core Internals
- **CPython & GIL**: `01_core_internals/01_cpython_and_gil.py`
  - Explains the Global Interpreter Lock and its impact on threading.
- **Garbage Collection**: `01_core_internals/02_garbage_collection.py`
  - Reference counting, circular references, and the `gc` module.
- **Weak References**: `01_core_internals/03_weak_references.py`
  - `weakref`, `WeakKeyDictionary`, `WeakValueDictionary`.
- **Memory Optimization**: `01_core_internals/04_memory_optimization.py`
  - `__slots__`, `sys.getsizeof`, and memory profiling concepts.
- **Bytecode & Views**: `01_core_internals/05_bytecode_and_views.py`
  - `dis` module, `bytes` vs `bytearray`, and `memoryview`.

### 02. Data Structures
- **Arrays**: `02_data_structures/01_arrays_and_bytes.py`
  - `array` module vs Lists.
- **Collections**: `02_data_structures/02_collections_module.py`
  - `deque`, `namedtuple`, `Counter`, `defaultdict`.
- **Heaps**: `02_data_structures/03_heaps.py`
  - Priority queues with `heapq`.
- **Comprehensions**: `02_data_structures/04_comprehensions.py`
  - Advanced list, dict, set comprehensions and nesting.

### 03. OOP Patterns
- **Inheritance & MRO**: `03_oop_patterns/01_inheritance_mro.py`
  - Multiple inheritance and Method Resolution Order.
- **Encapsulation & ABCs**: `03_oop_patterns/02_encapsulation_abc.py`
  - Private/Protected members, Abstract Base Classes.
- **Methods & Decorators**: `03_oop_patterns/03_decorators_and_methods.py`
  - `staticmethod`, `classmethod`, and custom decorators.
- **Metaclasses**: `03_oop_patterns/04_metaclasses.py`
  - Class creation, `type`, and custom metaclasses.
- **Dataclasses**: `03_oop_patterns/05_dataclasses.py`
  - `dataclasses` module, `__post_init__`, immutability.

### 04. Concurrency
- **Threads & Processes**: `04_concurrency/01_threads_processes.py`
  - `threading` vs `multiprocessing`, race conditions, shared memory.
- **Asyncio**: `04_concurrency/02_asyncio_basics.py`
  - Coroutines, event loops, `async`/`await`.

### 05. Functional Programming
- **Iterators & Generators**: `05_functional/01_iterators_generators.py`
  - Custom iterators, `yield`, `yield from`.
- **Functional Tools**: `05_functional/02_functional_tools.py`
  - `map`, `filter`, `reduce`, `operator`, `functools`, Walrus operator.

### 06. Resource Management
- **Context Managers**: `06_resource_management/01_context_managers.py`
  - `with` statement, `__enter__/__exit__`, `contextlib`.

### 07. Serialization
- **Pickle & JSON**: `07_serialization/01_pickle_json.py`
  - Object serialization, custom pickling with `__getstate__`.

### 08. Testing
- **Pytest**: `08_testing/01_pytest_example.py`
  - Fixtures, parameterized testing, setup/teardown.

## How to Use

1. **Navigate** to the directory of the topic you are interested in.
2. **Read** the docstring at the top of the file for an explanation.
3. **Run** the script to see the output and demonstration.

```bash
python3 01_core_internals/01_cpython_and_gil.py
```

For testing examples, install `pytest` and run:

```bash
pip install pytest
pytest 08_testing/01_pytest_example.py
```

## Prerequisites

- Python 3.8+ (for Walrus operator and recent asyncio features)
- `pytest` (for testing examples)
