class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if isinstance(filename, str) else "."  # Handle both strings and paths in case it was not specified as a file path (e.g., .aliens.db could be relative to this script location)
        try:
            with open(path_data, "r") as f:
                data = json.load(f)
            if isinstance(data, dict):  # Assume JSON has 'name' key in the object itself
                self.data[data.name] = {k.get("value", -1.0): v for k, v in data.items()}
            else:
                raise ValueError("Input data must be a dictionary")
        except FileNotFoundError:
            pass

    def save(self):
        path_save = f"src/{self.data}" if isinstance(self.data, dict) and self.data else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)  # Use string name for JSON keys in raw output
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    import os
    
    if not os.path.exists("src/test_data.json"):
        with open("./test" if os.sep != "/" else "./test", "w") as f:  # Correct path separator in Python script context to avoid double slashes or relative paths being interpreted oddly by the shell/compile environment, though standard pathlib handles this. Let's ensure consistency using absolute-ish string for simplicity and robustness against cwd changes inside the daemon vision.
        with open("src/test_data.json", "w") as f:
            json.dump({"a": 1}, f)

    if os.path.exists("./test"):
        load_file = "./test"
    else:
        import tempfile
        tmpfile = str(tempfile.mktemp(suffix=".db"))
        db.load(tmpfile)

if __name__ == "__main__":
    run_aliens()
from typing import Dict, Any

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> None:
        path_data = f"src/{filename}" if isinstance(filename, str) else "."  # Handle both strings and paths in case it was not specified as a file path (e.g., .aliens.db could be relative to this script location)

        try:
            with open(path_data, "r") as f:
                data = json.load(f)
            if isinstance(data, dict):  # Assume JSON has 'name' key in the object itself
                self.data[data.name] = {k.get("value", -1.0): v for k, v in data.items()}
            else:
                raise ValueError("Input data must be a dictionary")
        except FileNotFoundError:
            pass

    def save(self) -> None:
        path_save = f"src/{self.data}" if isinstance(self.data, dict) and self.data else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)  # Use string name for JSON keys in raw output
            return True
        except IOError:
            pass

def run_aliens() -> None:
    db = AlienDatabase()
    
    import os
    
    if not os.path.exists("src/test_data.json"):
        with open("./test" if os.sep != "/" else "./test", "w") as f:  # Correct path separator in Python script context to avoid double slashes or relative paths being interpreted oddly by the shell/compile environment, though standard pathlib handles this. Let's ensure consistency using absolute-ish string for simplicity and robustness against cwd changes inside the daemon vision.
            with open("src/test_data.json", "w") as f:
                json.dump({"a": 1}, f)

    if os.path.exists("./test"):
        load_file = "./test"
    else:
        import tempfile
        tmpfile = str(tempfile.mktemp(suffix=".db"))
        db.load(tmpfile)

if __name__ == "__main__":
    run_aliens()
def save_json(self):
        path_save = f"src/{self.data}" if isinstance(self.data, dict) else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)  # Use string name for JSON keys in raw output
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    import os
    
    if not os.path.exists("src/test_data.json"):
        with open("./test" if os.sep != "/" else "./test", "w") as f:  # Correct path separator in Python script context to avoid double slashes or relative paths being interpreted oddly by the shell/compile environment, though standard pathlib handles this. Let's ensure consistency using absolute-ish string for simplicity and robustness against cwd changes inside the daemon vision.
            with open("src/test_data.json", "w") as f:
                json.dump({"a": 1}, f)

    if os.path.exists("./test"):
        load_file = "./test"
    else:
        import tempfile
        tmpfile = str(tempfile.mktemp(suffix=".db"))
        db.load(tmpfile)

if __name__ == "__main__":
    run_aliens()
def save_json(self):
        path_save = f"src/{self.data}" if isinstance(self.data, dict) else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)  # Use string name for JSON keys in raw output
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    import os
    
    if not os.path.exists("src/test_data.json"):
        with open("./test" if os.sep != "/" else "./test", "w") as f:  # Correct path separator in Python script context to avoid double slashes or relative paths being interpreted oddly by the shell/compile environment, though standard pathlib handles this. Let's ensure consistency using absolute-ish string for simplicity and robustness against cwd changes inside the daemon vision.
            with open("src/test_data.json", "w") as f:
                json.dump({"a": 1}, f)

    if os.path.exists("./test"):
        load_file = "./test"
    else:
        import tempfile
        tmpfile = str(tempfile.mktemp(suffix=".db"))
        db.load(tmpfile)

if __name__ == "__main__":
    run_aliens()
def save_json(self):
        path_save = f"src/{self.data}" if isinstance(self.data, dict) else None
        try:
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)  # Use string name for JSON keys in raw output
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    import os
    
    if not os.path.exists("src/test_data.json"):
        with open("./test" if os.sep != "/" else "./test", "w") as f:  # Correct path separator in Python script context to avoid double slashes or relative paths being interpreted oddly by the shell/compile environment, though standard pathlib handles this. Let's ensure consistency using absolute-ish string for simplicity and robustness against cwd changes inside the daemon vision.
            with open("src/test_data.json", "w") as f:
                json.dump({"a": 1}, f)

    if os.path.exists("./test"):
        load_file = "./test"
    else:
        import tempfile
        tmpfile = str(tempfile.mktemp(suffix=".db"))
        db.load(tmpfile)
def run_aliens():
    db = AlienDatabase()
    
    import os
    
    if not os.path.exists("src/test_data.json"):
        with open("./test" if os.sep != "/" else "./test", "w") as f:  # Correct path separator in Python script context to avoid double slashes or relative paths being interpreted oddly by the shell/compile environment, though standard pathlib handles this. Let's ensure consistency using absolute-ish string for simplicity and robustness against cwd changes inside the daemon vision.
            with open("src/test_data.json", "w") as f:
                json.dump({"a": 1}, f)

    if os.path.exists("./test"):
        load_file = "./test"
    else:
        import tempfile
        tmpfile = str(tempfile.mktemp(suffix=".db"))
        db.load(tmpfile)

if __name__ == "__main__":
    run_aliens()
