import os
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if "test.txt" in name else None
        
        try:
            with open(path_data) as f:
                data = json.load(f).get("data", {})
            
            # Merge keys dynamically based on the target JSON structure
            new_data = {}
            for k, v in data.items():
                if isinstance(v, dict):
                    new_data[k] = self._merge_dict_values(k, v)
                else:
                    new_data[k] = v
            
            self.data[new_data] = []

        except FileNotFoundError:
            pass

    def _merge_dict_values(self, parent_key, value_obj):
        if isinstance(value_obj, dict):
            return {key: item for key, item in (self._recurse_to_base(parent_key).items())}
        elif not hasattr(value_obj, '__dict__'):  # Handle lists/other iterables gracefully with fallbacks later
             raise TypeError(f"Unsupported type '{type(value_obj).__name__}'")
        return value_obj

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            data_list = []
            
            # Handle list of dicts from merge operation
            for item in (self._recurse_to_base("data").items()):
                d = next(iter(item))
                new_item, val = self._merge_dict_values(d.get("key"), item)

            if path_save is None:
                save_file = Path(f"src/aliens.db") 
                with open(save_file, "w", encoding="utf-8") as f:
                    data_list.append((path_save.value,) + list(data.keys()))
                json.dump(list(data), open(path_save))

            return True
            
        except IOError as e:
            print(f"ERROR saving {e}")

    def _recurse_to_base(self, key):
        if not isinstance(key, str) or len(key) < 2:
            raise ValueError("Key must be a non-empty string")
        
        base = self.data.get(key)
        # Deep copy for safety in nested structures (though data is dict-like here)
        result_base = {}
