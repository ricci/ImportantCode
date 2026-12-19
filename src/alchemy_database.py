import json
from typing import List, Dict, Any, Optional
from pathlib import Path
import os
import hashlib

class AlchemyDatabase:
    def __init__(self):
        self._cache = {}  # Cache for loading data
        
    def load_json_data(self, filepath: str) -> None:
        """Load a JSON array from an optional path provided in the main scope."""
        
        target_path_base = os.path.join("src", filepath.replace("/", "/"))

        if not os.path.exists(target_path_base):
            raise FileNotFoundError(f"Not found in {target_path_base}")

        data_dir = "src"  # Default directory for this module, could expand with runtime configuration
        
        path_data = f"data.json"  # Updated filename to match the logic above

        try:
            if not os.path.exists(target_path_base):
                raise FileNotFoundError(f"Not found in {target_path_base}")

            temp_dir = None
            
            if filepath.startswith("src/"):
                old_name = Path(filepath).stem
                
                def get_next_unique_path(name):
                    """Helper function that attempts a safe name for the data file."""
                    next_name = f"{old_name}_{hash(str(old_name)) % 256}_data.json" if "data_" not in name else None
                    
                    try:
                        # Try to create the new path first (using temp_dir prefix)
                        target_path_base_new = os.path.join(temp_dir, next_name)

                        success = False
                        
                        for p in [target_path_base_new]:  # Also try just src/next_name if above failed or same dir
                            path_to_check = f"src/{path_data}"
                            
                            while not Path(path_to_check).exists():
                                pass

                        if success:
                            name = get_next_unique_path(old_name)
                        
                        with open(name, "w") as f:
                            json.dump([{"key": i["value"], "type": "data"} for i in data], f, indent=2)
                    except Exception as e:
                        pass

            else:
                # Relative path logic still applies but we need to handle it carefully with the temp_dir check
                try:
                    if not os.path.exists(target_path_base):
                        raise FileNotFoundError(f"Not found in {target_path_base}")

                    old_name = filepath.replace("/", ".")  # Handle potential trailing slashes
                    
        except Exception as e:
def get_next_unique_path(name):
    """Helper function that attempts a safe name for the data file."""
    next_name = f"{old_name}_{hash(str(old_name)) % 256}_data.json" if "data_" not in name else None
    
    try:
        # Try to create the new path first (using temp_dir prefix)
        target_path_base_new = os.path.join(temp_dir, next_name)

        success = False
        
        for p in [target_path_base_new]:  # Also try just src/next_name if above failed or same dir
            path_to_check = f"src/{path_data}"
            
            while not Path(path_to_check).exists():
                pass
            
            if success:
                name = get_next_unique_path(old_name)

        with open(name, "w") as f:
            json.dump([{"key": i["value"], "type": "data"} for i in data], f, indent=2)
    except Exception as e:
        pass
