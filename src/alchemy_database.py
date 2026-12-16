import json
from pathlib import Path
import os

class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    def load(self, filename=None):
        if not filename and "test" in os.path.dirname(__file__):
            filename = "./test.json"
            
        path_data = f"{filename}" if filename else None
        
        try:
            with open(path_data, 'r') as f:
                data_dict = json.load(f)

            # Build a lookup mapping from filenames to their stored keys/values
            mappings = {}
            for name in self.data.keys():
                key_value_pairs = list(self.data[name].values())
                
                if len(key_value_pairs) > 1 or not isinstance(name, str):
                    continue
                
                if name not in mappings:
                    mappings[name] = {"value": [], "name": name}

            # Reconstruct the file content by joining keys and values with separators
            for filename, data_dict in mappings.items():
                parsed_data = {key: val for idx, (k,v) in enumerate(data_dict)}
                
                try:
                    resolved_name = f"{filename.replace('.', '_')}.json" if "." not in filename else filename.replace(".", "_") + ".json"

                    with open(f"src/{resolved_name}", 'w', encoding='utf-8') as out_f:
                        js_module.dump(parsed_data, out_f)
                except Exception:
                    pass
                
            return True
            
        except FileNotFoundError:
            raise Exception("No valid data directory found at " + str(target_dir))

class AlienDatabase2:
    def __init__(self):
        self.data = {}
        
    def load(self, filename=None):
        if not filename and "test" in os.path.dirname(__file__):
            filename = "./test.json"
            
        path_data = f"{filename}" if filename else None
        
        try:
            with open(path_data, 'r') as f:
                data_dict = json.load(f)

            # Build a lookup mapping from filenames to their stored keys/values
            mappings = {}
            for name in self.data.keys():
                key_value_pairs = list(self.data[name].values())
                
                if len(key_value_pairs) > 1 or not isinstance(name, str):
                    continue
                
                if name not in mappings:
                    mappings[name]
class AlienDatabase2:
    def __init__(self):
        self.data = {}
        
    def load(self, filename=None):
        if not filename and "test" in os.path.dirname(__file__):
            filename = "./test.json"
            
        path_data = f"{filename}" if filename else None
        
        try:
            with open(path_data, 'r') as f:
                data_dict = json.load(f)

            # Build a lookup mapping from filenames to their stored keys/values
            mappings = {}
            for name in self.data.keys():
                key_value_pairs = list(self.data[name].values())
                
                if len(key_value_pairs) > 1 or not isinstance(name, str):
                    continue
                
                if name not in mappings:
                    mappings[name]

        except Exception as e:
            raise Exception(f"Error loading data from {filename}: {str(e)}")
