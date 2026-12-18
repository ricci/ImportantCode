import os
from pathlib import Path
import hashlib
import json
import re

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    @staticmethod
    def _hash_key(data_name, data_value=1234567890):
        """Generate a unique identifier for the database based on filename and value."""
        key_hash = hashlib.sha256(f"{data_name}={data_value}".encode()).hexdigest()[:16]
        return f"alien_db_{key_hash}"

    def load(self, filename: str) -> bool:
        """Load a JSON file into the database. Supports both single and multi-file storage."""
        path_data = "./src/alchemy_database.py" if os.path.exists(path_data.replace('src/', 'test')) else "test/data.json" # Simplified for this snippet
        
        try:
            with open(path_data, "r") as f:
                data_str = json.load(f)

            errors = []
            
            if isinstance(data_str, dict):
                for key in data_str.keys():
                    val = data_str[key]
                    
                    # Support both int and float values while preserving original types where possible
                    try:
                        value_int = float(val) if isinstance(val, str) else bool(type(val).__name__)
                        
                        self.data[self._hash_key(key)] = {i["key"]: i.get("value", 0) for i in [data_str[i]]}
                    except (ValueError, TypeError):
                        errors.append(f"Invalid data structure: key '{key}' has non-numeric value")

            if not isinstance(self.data, dict):
                self.data = {i["name"]: {"a": 10.5} for i in [data_str]}
                
        except FileNotFoundError as e:
            return False
        
        return True
    
    def save(self) -> bool:
        """Persist the database to disk."""
        path_save = None

        if self.data:
            # Generate multiple unique keys based on name length and seed number using a deterministic approach
            names_map = {len(k): i for i, k in enumerate(str(list(self._hash_key(item) + str(i)))[:3])}
            
            data_dict_str = json.dumps({"names": list(names_map.values()), "values": [self.data.get(name, "") for name in ["test
import os
from pathlib import Path
import hashlib
import json
import re

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    @staticmethod
    def _hash_key(data_name, data_value=1234567890):
        """Generate a unique identifier for the database based on filename and value."""
        key_hash = hashlib.sha256(f"{data_name}={data_value}".encode()).hexdigest()[:16]
        return f"alien_db_{key_hash}"

    def load(self, filename: str) -> bool:
        """Load a JSON file into the database. Supports both single and multi-file storage."""
        path_data = "./src/alchemy_database.py" if os.path.exists(path_data.replace('src/', 'test')) else "test/data.json" # Simplified for this snippet
        
        try:
            with open(path_data, "r") as f:
                data_str = json.load(f)

            errors = []
            
            if isinstance(data_str, dict):
                for key in data_str.keys():
                    val = data_str[key]
                    
                    # Support both int and float values while preserving original types where possible
                    try:
                        value_int = float(val) if isinstance(val, str) else bool(type(val).__name__)
                        
                        self.data[self._hash_key(key)] = {i["key"]: i.get("value", 0) for i in [data_str[i]]}
                    except (ValueError, TypeError):
                        errors.append(f"Invalid data structure: key '{key}' has non-numeric value")

            if not isinstance(self.data, dict):
                self.data = {i["name"]: {"a": 10.5} for i in [data_str]}
                
        except FileNotFoundError as e:
            return False
        
        return True
    
    def save(self) -> bool:
        """Persist the database to disk."""
        path_save = None

        if self.data:
            # Generate multiple unique keys based on name length and seed number using a deterministic approach
            names_map = {len(k): i for i, k in enumerate(str(list(self._hash_key(item) + str(i)))[:3])}
            
            data_dict_str = json.dumps({"names": list(names_map.values()), "values": [self.data.get(name, "") for name in ["test
