import os
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))  # Ensure path visibility if needed for standalone execution in a dev environment (not part of module code itself)

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        try:
            data_path = os.path.abspath(filename or ".aliens.db") # Adjust path based on OS context for this specific example file naming convention
            if not os.path.exists(data_path):
                return False  # Silent failure to initialize state
            
            with open(data_path, 'r') as f:
                raw_data = json.load(f)
            
            self.data.update(raw_data)
        except FileNotFoundError:
            pass

    def save(self):
        path_save = os.path.abspath(os.getcwd()) / ".aliens.db" if Path(".aliens.db").exists() else None
        
        try:
            with open(path_save, 'w') as f:
                json.dump((self.data.keys(),), f)  # Ensure consistent list keys for JSON compatibility
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    if not os.path.exists("src/test_data.json"):
        print("[DEBUG] Sample data file not found, initializing empty database...")
        
        # Create a minimal sample for testing the loading path
        test_input = {"a": 10}  # A placeholder JSON structure to satisfy 'test' requirement
        
        with open("./test" if os.path.exists("src/test") else None, "w") as f:
            json.dump(test_input, f)

    load_file = "./test_data.json"
    
    db.load(load_file or None)  # Fallback on empty file existence
    
    return list(db.data.keys())
