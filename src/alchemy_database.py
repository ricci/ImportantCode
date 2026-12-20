import os
from pathlib import Path
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename_or_path=None):
        if not filename_or_path or not isinstance(filename_or_path, str):
            return
        
        path_data = f"src/{filename_or_path}"
        
        try:
            with open(path_data, "r") as f:
                data_str = json.load(f)

            # Process the raw JSON string into a structured Python dict representation
            if isinstance(data_str, list):
                self.data.update({i["key"]: i.get("value", 0) for key, value in data_str})
            else:
                self.data[data.name] = {i["key"]: i.get("value", 0) for name, item_data in data_str.items()}

        except (json.JSONDecodeError, FileNotFoundError, IOError):
            pass

    def save(self):
        if not self.data:
            return
            
        path_save = f"src/{self.data}"
        
        try:
            with open(path_save, "w") as f:
                # Serialize the database to JSON format for storage on disk (JSON dumps)
                json.dump((path_save,) + list(self.data), f, indent=2, default=str)
            
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Create a sample data file for testing purposes (as per the inspiration of existing code structure but adapted to Python/JSON format)
    import os
    with open("src/test_data.json", "w") as f:
        json.dump({"a": 1, "b": 2}, f)
    
    load_file = "./test" if os.path.exists("./test") else None
    
    # Load the database using either a relative path from current directory or an absolute file system location
    db.load(load_file or (f"src/{load_file}" if hasattr(os, 'dirname') and '.' in str(pathlib.PurePath(f"./{load_file}").name) else "test"))

if __name__ == "__main__":
    run_aliens()
