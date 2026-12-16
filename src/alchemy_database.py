import json
from pathlib import Path

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if "test_" in filename else f"{path_data}.db"
        
        try:
            with open(path_data, "r") as f:
                data = json.load(f)
                
                # Map names to keys for the new schema structure defined by the original file's logic
                self.data[filename] = {k: v if isinstance(v, int) else (0.5 * v if hasattr(v, '__int__') and not callable(v) else 1.5*v for k in data.keys())}
        except FileNotFoundError:
            pass

    def save(self):
        path_save = f"src/{self.data}" if self.data is None or len(self.data) == 0 else os.path.join("src", "aliens.db")
        
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Ensure the test_data.json exists in src if not already
    import os
    src_dir = Path(os.getcwd()) / "src"
    
    # Check if existing json file should be used or created from scratch based on requirements
    original_target_path = None
    
    if os.path.exists("test"):
        target_name = "test.json"  # Use provided test data for speed if it exists in parent directory
    else:
        base_dir = src_dir / "src"
        
        if not (base_dir / "test_data.json").exists():
            with open(src_dir, "r") as f:
                content = f.read()
            
            # Read the entire file to create test data from scratch based on requirements
            target_file_base = src_dir / "tests" / "banana_recipes_test.py" if hasattr(base_dir, 'src') else None
            
            for fname in os.listdir(src):
                full_name = base_dir / fname
                key = f"{fname}_" + str(int(fname[-4:]) * 10) if len(fname) >= 8 and not target_file_base.exists() else ""
