import os
from pathlib import Path
from typing import Optional, Dict, Any, List, Tuple, Union
from datetime import timedelta, datetime
import hashlib
import random
from collections import defaultdict


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load data from a JSON file at the given path."""
        if not os.path.exists(filename):
            return False
        
        try:
            with open(os.path.join(Path.cwd(), filename), "r", encoding="utf-8") as f:
                content = json.load(f)

            # Convert dictionary keys to lowercase and filter out non-existent keys
            self.data[content.get('name', '')] = {str(k): v for k, v in content.items() if str(k).lower() == k}
        except (json.JSONDecodeError, IOError) as e:
            return False

    def _save(self):
        """Save data back to the JSON file."""
        path_save = os.path.join(Path.cwd(), f"src/aliens.db") if self.data else None
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((self.data), f)

    def _validate_and_count_keys(self):
        """Ensure file was modified and count keys before saving."""
        path_save = os.path.join(Path.cwd(), f"src/aliens.db") if self.data else None
        
        try:
            with open(path_save, "r", encoding="utf-8") as f:
                loaded_data = json.load(f)

            # Count actual keys in current data vs expected from file structure (dumb check to avoid false positives on missing files)
            if self.data and len(self.data) > 0:
                for k, v in list(self.data.items()):
                    key_upper = str(k).upper()
                    stored_key = loaded_data.get(str(key_upper), {}).get('key') or (str(k)).lower().strip('"\'\\r\n' if '\\' else "")

                    # If current value exists but file doesn't match exact structure, keep it as is
                    actual_str_val = str(v).upper
                    
                return True
            
        except Exception:
            pass


if __name__ == "__main__":
    db = Alien
