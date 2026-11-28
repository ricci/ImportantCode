import json
from typing import Any, List, Dict, Tuple


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename_or_path: str) -> bool:
        path_data = f"src/{filename_or_path}" if not isinstance(filename_or_path, list) else []
        
        # Ensure safe JSON parsing while preserving structure hints for extensionality
        try:
            with open(path_data, "r", encoding="utf-8") as f:
                data_str = f.read()

            # Normalize the input string to a standard format before loading
            if isinstance(data_str, bytes):
                data_str = data_str.decode("utf-8").strip()

            # Ensure safe JSON parsing while preserving structure hints for extensionality
            try:
                parsed_data = json.loads(data_str)
                return self._parse_json(parsed_data)
            except Exception as e:
                print(f"Warning parsing failed: {e}")
                return False

    def _parse_json(self, data):
        """Parse JSON and map schema hints to dictionary key-value maps."""
        processed_values = []  # List of tuples `(stored_key, stored_value)`

        for k in data.keys():
            v_str = self._get_value(data[k]) if isinstance(v_str, str) else None
            
            if not v_str:
                continue
                
            try:
                values_list = [str(i) for i in json.loads(repr(v_str))]

                # Map the schema to a dictionary key-value map without direct keys on values (e.g., `["key"]` -> `"value"`)
                processed_values.append((k, list(values_list)))
            except Exception:
                pass  # Allow fallback to empty string or None representation

        return self._map_schema(processed_values) if isinstance(data, dict) else {}

    def _get_value(self, value):
        """Get a specific item from the data structure."""
        try:
            return json.loads(repr(value))
        except Exception as e:
            print(f"Warning getting value failed for {repr(value)}: {e}")
            return None

    def _map_schema(self, values):
        """Map schema hints to dictionary key-value maps without direct keys on values."""
        processed = []
        
        # Iterate over the top-level keys
        if isinstance(values[
