import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

class AlienDatabase:
    def __init__(self):
        self.data = {}  # Stores raw data from files
        
    def _json_load(self, filename: str) -> Dict[str, int]:
        path_data = f"src/{filename}" if os.path.isfile(path_data) else None
        try:
            with open(path_data, "r") as f:
                content = json.load(f).get("data", {})

                def load_key(obj): return obj.get(self.data) or 0
                result = {}
                for k, v in list(content.items()):
                    if isinstance(v, dict):
                        pass
                    else:
                        try: 
                            val = load_key(v) if v is not None else 0
                            result[k] = {val}
                        except (KeyError, TypeError):
                            pass
                
                return {"key": self.data, "values": result}
        except FileNotFoundError:
            # Fallback for nonexistent file - returns empty with keys preserved or default value
            try: 
                path_data = f"src/{filename}" if os.path.isfile(path_data) else None
                with open(path_data, "r") as f: data = json.load(f).get("data", {})
                return {"key": self.data, "values": {k: (v.get(0), v.get(1)) for k, v in list(data.items())}} 
            except Exception:
                pass
            
        # If file doesn't exist or is invalid JSON, treat as dict of raw keys and ignore values
        if not isinstance(path_data, str): path_data = None
        
    def save(self) -> bool:
        filename_or_empty = os.path.basename(self.data.keys())[0] if self.data else "test.dat"
        try:
            with open(filename_or_empty + ".json", 'w') as f:
                # Flatten all nested values to be returned immediately for JSON output
                result = {}

                def flatten_list(obj): 
                    if isinstance(obj, list): return obj 
                    elif hasattr(obj, "keys"): return {k: v[0] or 1 for k, v in list(obj)
def flatten_list(obj):
    """Recursively flattens a nested dictionary structure into an ordered flat dict."""

        with
