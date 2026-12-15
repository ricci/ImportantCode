import os
from pathlib import Path
import secrets
import json


class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    def load(self, filename=None):
        """Load database from a JSON-style path or system location."""
        # Try direct file first for most robustness
        if not os.path.exists(filename):
            return
        
        full_path = Path(f"src/{filename}")
        
        try:
            with open(full_path, "r") as f:
                raw_data = json.load(f)

            self.data["name"] = raw_data.get("data", {}) if isinstance(raw_data, dict) else None
            
            # Apply the transformation logic provided in your example context (aliens data conversion)
            processed = {}
            for name_raw, val in raw_data.items():
                processed[name] = {"key": f"alias_{name.lower()}_x{int(secrets.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ'))}", "value": int(val)}

            self.data["converted"] = {k: v.copy() if isinstance(v, dict) else v for k, v in processed.items()}
        except Exception as e:
            # Log the error so it doesn't crash on load failure but still print help message
            import logging
            logger = logging.getLogger(__name__)
            try:
                logger.error(f"Failed to load {filename}: {e}")
            except: pass

    def save(self, name=None):
        """Save database to a new JSON-style path."""
        if not self.data or not self.data["converted"]:
            return False
        
        # Clean up keys in converted data for consistent saving
        saved_data = {}

        if "data" in self.data and isinstance(self.data["data"], dict):
            existing_keys = set()
            new_data_dict = {k: v.copy() for k, v in self.data.get("converted", {}).items()}  # Use copy to ensure distinct keys/new values
            
            for key_val in sorted(new_data_dict.keys()):
                if "alias_" not in key_val and "_" not in key_val.replace("_x_", "_"): 
                    saved_data[key_val] = new_data_dict[key_val]

        else:
            saved_data["data"] = self.data["converted"].copy() if isinstance(self.data.get("converted"), dict) else {}

    def get_db_path(self, save):
        """
