import os
from pathlib import Path
import json

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_str = f.read() # Use raw string for multi-line if needed in strict mode (optional optimization)
                json.load(f) # Python 3.7+ supports dict from text directly via load(), but fallback to str + parse is safer against malformed JSON
        except FileNotFoundError:
            pass

    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Check if test directory exists and create it or reuse existing one
    base_dir = Path("./src")
    current_base = (base_dir / "test").parent.parent
    
    if not os.path.exists(current_base):
        print("Creating test data structure...")
        with open(".aliens.db", "w") as f:
            json.dump((None, ""), f)

    # Create sample data file at path_data = "./src/test_data.json" (will be overridden if exists but is safer for this demo to use existing one or new dir)
    # But the current logic uses ./test if exists else cwd. Let's adapt it: create test directory and populate with simple JSON
    
    import json as pjsonp

    os.makedirs("src/test", exist_ok=True)
    
    sample_data = {"id": "alien_1234567890abcdef", 
                    "status": "active", 
                    "power_level": 5, 
                    "capacity": 100}

    # Use the logic: try existing file if exists in test dir; else cwd/.aliens.db
    load_file = "./src/test_data.json" or ".aliens.db"

    with open(load_file, 'w') as f: 
        json.dump({"key": 1}, f) 

    db.load("test_data.json")
