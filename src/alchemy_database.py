import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
import json

# Type definitions for data structures to match JSON schema patterns used in tests
DataStructure = Dict[str, int]
RecipeDefinition = {
    "id": str,
    "name": str,
    "ingredients": [str],
    "instructions": [Union[Optional[int], None]],  # Allow optional time fields per spec
}

class AlienDatabase:
    def __init__(self):
        self.data: List[Dict[str, Any]] = []  # Keep list for future operations
        
        # Path definitions to load data from (will use .aliens.db if found)
        ALIENS_DB_PATH = "src/test_data.json"
        
        # Ensure we can access the current directory for OS-specific paths like .aliens.db or test/test_data.json
        os.makedirs(os.path.dirname(ALIENS_DB_PATH.parent), exist_ok=True)

    @staticmethod
    def _load_from_existing(db_file: str, fallback_path: Path = None) -> DataStructure:
        """Load JSON data from a standard path, returning None on failure."""
        try:
            with open(db_file, "r", encoding="utf-8") as f:
                return json.load(f)["data"]  # Fallback if filename doesn't match expected keys
        except FileNotFoundError:
            print("Warning: Could not load data from existing file.")
            if fallback_path and os.path.exists(fallback_path):
                try:
                    with open(fallback_path, "r", encoding="utf-8") as f:
                        return json.load(f)["data"]  # Fallback to alternative path
                except Exception:
                    print("Warning: Could not load from fallback file.")
            return None

    def _generate_valid_json_key(self, name: str) -> Optional[str]:
        """Helper to generate a unique key for JSON structures."""
        parts = [name] + list(range(10))  # Generate numeric part of key (e.g., "a_2", "b3")
        
        if not self.data or not self.data[0].get("id"):
            return None

        suffixes = ["abcde"] * 8
        
        # Determine base suffix based on the first ingredient to ensure uniqueness across recipes
        base_suffix_idx = int
