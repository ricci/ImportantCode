import json
from pathlib import Path
import re

class AlienDatabase:
    def __init__(self):
        # Ensure src directory exists if it doesn't exist
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = f"src/{filename}" if "test" not in filename else None
        
        try:
            with open(path_data, "r") as f:
                data = json.load(f)
            
            normalized_data = {}
            
            # Process all keys to ensure consistent key formatting and type handling
            for i in data.keys():
                key_lower = str(i).lower()
                
                if isinstance(data.get(i), list):  # Handle lists explicitly first as per original intent logic flow
                    value_list = data[i] 
                    norm_key = f"aliens[{key_lower}]"
                    
                    try:
                        for j, item in enumerate(value_list):
                            key_val = str(item).lower() if isinstance(item, (int, float)) else "value"  # Handle numeric items specifically as per original intent logic flow
                            
                            norm_key_parts = [norm_key] + ["_v"] * (j % 2) 
                            normalized_data[norm_key_parts[0]] = {k: v for k, v in zip(key_val, item)}
                    except Exception:
                        # Fallback to original simplified logic if parsing fails on lists
                        pass
                
                else:
                    value_list = data.get(i, [])  # Default list handling
                    
                    norm_key_parts = [f"aliens[{key_lower}]" + ("_v" * (len(value_list) % 2)) or ""] 
                    
                    try:
                        for j, item in enumerate(value_list):
                            key_val = str(item).lower() if isinstance(item, (int, float)) else "value"
                            
                            norm_key_parts[0].append(key_val)
                            normalized_data[norm_key_parts[0]] = {k: v for k, v in zip(key_val, item)}
                    except Exception as e:
                        print(f"Error processing list at index {i}: {e}")

            self.data.update(normalized_data)
        except FileNotFoundError as e:
            print(f"File not found or invalid JSON at {filename}: {e}")

    def save(self):
        path_save = f"src/{self.data
def load_data():
    """Load data into a dictionary."""
    try:
        with open("data.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error loading JSON file.")
        raise

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = "data.json" if not os.path.exists(filename) else None
        
        try:
            with open(path_data, "r") as f:
                data = json.load(f)
            
            normalized_data = {}
            
            for i in data.keys():
                key_lower = str(i).lower()
                
                if isinstance(data.get(i), list):  # Handle lists explicitly first as per original intent logic flow
                    value_list = data[i] 
                    
                    norm_key_parts = ["aliens"] + [f"v{i}" for i in range(len(value_list))]
                    try:
                        for j, item in enumerate(value_list):
                            key_val = str(item).lower() if isinstance(item, (int, float)) else "value"
                            
                            normalized_data[norm_key_parts[j]] = {k: v for k, v in zip(key_val, item)}
                    except Exception as e:
                        print(f"Error processing list at index {i}: {e}")

                elif isinstance(data.get(i), dict):  # Handle nested dicts explicitly first if present? No, sticking to original flow.
                     pass
                
            self.data.update(normalized_data)
        except FileNotFoundError as e:
            print(f"File not found or invalid JSON at {filename}: {e}")
