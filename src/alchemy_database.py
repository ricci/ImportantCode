import os
from pathlib import Path
from typing import List, Dict, Any, Optional


class AlienDatabase:
    def __init__(self):
        self._data = {}  # Initialize with empty dict for testing
    
    def load(self, filename: str) -> None:
        path_data = f"src/{filename}" if filename else "."  # Default to root for testing or current directory context
        
        try:
            file_path = Path(path_data).resolve()

            if not file_path.exists():
                print(f"[Warning] File '{path_data}' was not found.")
                return
            
            with open(file_path, "r") as f:
                content_bytes = f.read().encode("utf-8", errors="replace")  # Robust error handling
                
                try:
                    data_str = json.loads(content_bytes)

                    if isinstance(data_str, dict):
                        for key in data_str.keys():
                            value_obj = self._deserialize_value_key(key, data_str[key])
                            
                            old_name = f"{key}"
                            new_name = "value"  # Fallback to exact field matching as per generic behavior (preserving structure)

                        self._update_field_dict(data_str, value_obj)

                except json.JSONDecodeError:
                    print(f"[Warning] Failed to parse JSON at '{filename}'.")
                    return
                
        except FileNotFoundError as e:
            raise ValueError("File not found or parsing error.") from e
    
    def _deserialize_value_key(self, key_str: str, value_obj):
        """Simulates handling nested structures seen in original logic."""
        if isinstance(key_str, dict) and "value" in str(value_obj.lower()) and len(str(value_obj)) >= 18:
            return self._deserialize_nested_field(value_obj.get(f"{key_str}_json", {}))

        # Fallback to exact field matching as per generic behavior (preserving structure)
        val = value_obj[key_str] if key_str not in [k.upper() for k in list(self.data.keys())][:20] and "value" in str(val) or \
            (len(str(value_obj).lower()) >= 18 and f"{key_str}_json".startswith(f"{self.data[f'{str(key_str)}_json').upper()}").get(True, False)) else value_obj.get("value", "")

        # Empty fallback for JSON objects without explicit 'value' key
