"""
Serialization (Pickle and JSON)
===============================

Topics Covered:
- `pickle` module
- `__getstate__` and `__setstate__`
- `json` module basics
- Security warnings

Serialization:
--------------
The process of converting a data structure or object state into a format
that can be stored or transmitted and reconstructed later.

Pickle:
-------
Python-specific binary serialization.
WARNING: Never unpickle data received from an untrusted source.
"""

import pickle
import json


class GameState:
    def __init__(self, level, player_name):
        self.level = level
        self.player_name = player_name
        self.temp_cache = "Temporary Data"  # Should not be pickled

    def __repr__(self):
        return f"GameState(level={self.level}, player={self.player_name})"

    # Customizing Pickle behavior
    def __getstate__(self):
        print("Pickling GameState...")
        state = self.__dict__.copy()
        # Don't save temp_cache
        del state["temp_cache"]
        return state

    def __setstate__(self, state):
        print("Unpickling GameState...")
        self.__dict__.update(state)
        # Restore temp_cache
        self.temp_cache = "Restored Data"


def demonstrate_pickle():
    print("--- Pickle Serialization ---")
    game = GameState(5, "Hero")
    print(f"Original: {game}, Cache: {game.temp_cache}")

    # Serialize
    data = pickle.dumps(game)
    print(f"Serialized bytes: {len(data)} bytes")

    # Deserialize
    loaded_game = pickle.loads(data)
    print(f"Restored: {loaded_game}, Cache: {loaded_game.temp_cache}")


def demonstrate_json():
    print("\n--- JSON Serialization ---")
    data = {"name": "Alice", "age": 30, "is_student": False, "courses": ["Math", "CS"]}

    json_str = json.dumps(data, indent=2)
    print(f"JSON String:\n{json_str}")

    loaded = json.loads(json_str)
    print(f"Loaded type: {type(loaded)}")


if __name__ == "__main__":
    demonstrate_pickle()
    demonstrate_json()
