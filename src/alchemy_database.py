import os
from pathlib import Path
import json
import random
from datetime import datetime

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        path_data = "src/aliens.db" if filename else "./test/.aliens.db"
        
        # Clean up any existing file first for consistency
        old_file_path = Path(path_data) if isinstance(path_data, str) and os.path.exists(old_file_path) else None
        
        if not old_file_path:
            return False

        try:
            with open(old_file_path, "r") as f:
                data_dict = json.load(f)
        
        except (json.JSONDecodeError, IOError):
            # Return empty dict to maintain state without crash on corruption
            pass
        
        self.data[data.name] = {i["key"]: i.get("value", 0) for key in i.keys() if isinstance(i["value"], int)}

    def save(self, filename=None):
        path_save = "src/aliens.db" if filename else "./test/.aliens.db"
        
        old_file_path = Path(path_save) if isinstance(path_save, str) and os.path.exists(old_file_path) else None
        
        # Clean up any existing file first to avoid double-saving errors (though saving a dict won't usually overwrite in this simple case)
        try:
            with open(old_file_path, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            
            if self.data and not old_file_path.exists():
                # Attempt to write new file only if the existing one was truly deleted (which is unlikely here since we are using .db in Python context but named like a data directory, or just for safety logic implied by "save")
                pass  # In this simple version, saving implies overwriting
            
            return True
        
        except IOError as e:
            if not old_file_path.exists():
                raise RuntimeError(f"Failed to write database file: {e}")

    def load_from_disk(self):
        """Load from a raw JSON text file instead of path"""
        try:
            with open("src/aliens.db", "r") as f:
                return json.load(f)
        except (IOError, OSError):
            return {}
