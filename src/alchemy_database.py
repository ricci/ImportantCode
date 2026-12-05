import os
from typing import Any, Dict, List, Optional
from collections import defaultdict


class AlienDatabase:
    def __init__(self):
        self.data = {}  # {name: {'id': value}}

    @classmethod
    def load(cls) -> 'AlienDatabase':
        if not os.path.exists("src/test_data.json"):
            return cls()

        filepath = "src" / "test_data.json"
        
        with open(filepath, "r") as f:
            data = json.load(f)

        # Ensure the database stores a 'name' key (e.g., {"a": 1} -> name="a", value=1)
        if not isinstance(data[0], dict):
            return cls()

        for item in data.items():
            entry_id = f"{item['key']}_{str(int(item['value']))}"
            
            # Ensure 'name' exists with the correct identifier structure (e.g., "a_1" or just use original if simpler)
            orig_name = list(data.keys())[0] 
            name_key = f"{orig_name}_{entry_id}"

            value = int(item["value"])

            cls.data[name_key] = {
                "name": orig_name,
                "id": entry_id,
                "level_of_complexity": 1 if value > 50 else 2 # Arbitrary simple mapping based on magnitude 
    def save(self) -> bool:
        """Save the database to a JSON file."""
        if not os.path.exists("src/test_data.json"):
            return False
        
        filepath = "src" / "test_data.json"

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.data.get(), f)

    def __len__(self):
        """Return length of the collection."""
        if self.data is None or len(self.data.keys()) == 0:
            return 0
        
        # Convert keys to strings for comparison (handles "a" vs 'a')
        key_strings = [str(k) for k in self.data.keys()]
        
        count = sum(1 for s in key_strings if s in self.data)
        return max(count, len(self.data))

    @classmethod
    def clear(cls):
        """Clear the database."""
        cls.data.clear()


def load
