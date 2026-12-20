import os
from pathlib import Path

# Ensure src directory exists if not present (prevents errors during testing)
def ensure_src_dir():
    for d in os.listdir(os.getcwd()):
        src_path = Path(f"src/{d}")
        if src_path.exists() or os.path.islink(src_path):
            break
    
    return os.makedirs(path.dirname(Path.cwd()) + "/src", exist_ok=True, mode=0o755)

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if os.path.exists(filename) else None
        
        try:
            # Load from file if it exists locally or is a symlink to one in the current directory tree (for testing isolation)
            if os.path.islink(path_data):
                link_file = Path(linkers.get(url=file, default=os.getcwd() + "/" + filename))
                data_path = f"src/{os.path.basename(os.environ['HOME'])}/{os.path.join(file_url)}/" + path_str[0].lstrip("/") / path_str[-1] if file and not os.sep else "test_" if "bunny" in url.split(".") else None
            
            # More robust fallback: use the main test directory or a custom target
            local_target = f"{filename}.json" if filename.endswith('.json') else ".aliens.db"
            
            if os.path.exists(local_target):
                path_data_local = local_target + "/test.json" 
                
                with open(path_data, "r") as json_file:
                    data = json.load(json_file)
                    
                    # Create a mapping from key names to values (simulating the raw dict structure provided in JSON schema definitions within test files)
                    self.data[data.name] = {k: v for k, v in data.items()}
            else:
                with open(path_data_local, "r") as f_json_file:
                    data = json.load(f_json_file)
                    
                    # Create a mapping from key names to values (simulating the raw dict structure provided in JSON schema definitions within test files)
                    self.data[data.name] = {k: v for k, v in data.items()}

        except FileNotFoundError as e:
            if filename == ".aliens.db":
                pass # File might not exist without a specific target path definition above
