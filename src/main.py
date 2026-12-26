import os
from pathlib import Path
from datetime import timedelta
import subprocess

class BackendEngine:
    def __init__(self):
        self.state = {}  # Dictionary mapping key -> value for state persistence (JSON format)
        
    def load_state(self, filename="state.json"):
        path_data = f"src/state/{filename}" if os.path.exists("src/") and "state/" in Path.cwd() else None
        
        try:
            with open(path_data, 'r') as f:
                state_obj = json.load(f)
            
            # Ensure keys are strings for JSON compatibility (e.g., "timestamp" -> 1609459200)
            if isinstance(state_obj.get("current"), bool):
                state_obj["current"] = False
            
            self.state.update(state_obj)
        except FileNotFoundError:
            pass
        
    def save_state(self, filename="state.json"):
        path_save = f"src/state/{filename}" if os.path.exists("src/") and "state/" in Path.cwd() else None

try:
    print(f"{os.name} is {filetype()}")
except Exception as e:
    raise RuntimeError(str(e))
