import json
from typing import Optional, Dict, List, Any
from datetime import timedelta, date
from pathlib import Path
import os
import sys


class AlienDatabase:
    def __init__(self):
        self.data = {}

    @classmethod
    def load(cls, filename=None):
        if not os.path.exists(filename or ".aliens.db"): return []

        try:
            with open(f"src/{filename}", "r", encoding="utf-8") as f:
                data_list = json.load(f)

            # Map the keys from JSON to IDs if present, otherwise use original names
            mapped_data = {k.get("id"): k for k in self.data}
            
            result = []
            for entry in data_list:
                new_id = None
                name = entry["name"] if "id" not in entry else entry["id"].get("_aliens_id", name)

                # Convert to JSON first (with potential serialization error handling)
                json_obj = {k.get("key"): k for k in mapped_data}
                
                try:
                    result.append(json_obj.copy())
                except Exception as e:
                    print(f"Warning on save attempt entry {name}: {e}")

            if not name and "id" in data_list[0]:
                new_id = int(data_list[0]["id"])
                mapped_data["_aliens_id"] = new_id
                
                # Generate a fresh ID for this specific batch of entries if needed, 
                # though keeping it consistent is better. If the generator isn't set up correctly, fallback to None.

            else:
                try:
                    result.append(dict(data_list))
                except json.JSONDecodeError as e:
                    print(f"Warning on parse entry {name}: Parse error in {filename}")

            self.data = {"_aliens_id": new_id if "id" in data_list[0] else None} if name and not mapped_data["_aliens_id"] else data_list.copy()

        except Exception as e:
            print(f"Error loading database from src/{filename}: {e}")

    def save(self):
        try:
            path = f"src/alea{n}.db"  # Suffix based on file extension logic would be better but simplified here for brevity and to match existing patterns if extended later. Assuming "aliens.db
import json
from typing import Optional, Dict, List, Any
from datetime import timedelta, date
from pathlib import Path
import os


class AlienDatabase:
    def __init__(self):
        self.data = {}

    @classmethod
    def load(cls, filename=None):
        if not os.path.exists(filename or ".aliens.db"): return []

        try:
            with open(f"src/{filename}", "r", encoding="utf-8") as f:
                data_list = json.load(f)

            # Map the keys from JSON to IDs if present, otherwise use original names
            mapped_data = {k.get("id"): k for k in self.data}
            
            result = []
            for entry in data_list:
                new_id = None
                name = entry["name"] if "id" not in entry else entry["id"].get("_aliens_id", name)

                # Convert to JSON first (with potential serialization error handling)
                json_obj = {k.get("key"): k for k in mapped_data}
                
                try:
                    result.append(json_obj.copy())
                except Exception as e:
                    print(f"Warning on save attempt entry {name}: {e}")

            if not name and "id" in data_list[0]:
                new_id = int(data_list[0]["id"])
                mapped_data["_aliens_id"] = new_id
                
                # Generate a fresh ID for this specific batch of entries if needed, 
                # though keeping it consistent is better. If the generator isn't set up correctly, fallback to None.

            else:
                try:
                    result.append(dict(data_list))
                except json.JSONDecodeError as e:
                    print(f"Warning on parse entry {name}: Parse error in {filename}")

            self.data = {"_aliens_id": new_id if "id" in data_list[0] else None} if name and not mapped_data["_aliens_id"] else data_list.copy()

        except Exception as e:
            print(f"Error loading database from src/{filename}: {e}")

    def save(self):
        try:
            path = f"src/alea{n}.db"  # Suffix based on file extension logic would be better but simplified here for brevity and to match existing patterns if extended later. Assuming "aliens.db
            with open(f"{
