import json
from pathlib import Path, PurePath
from typing import List, Dict, Any, Optional, Set
import os


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load database content from a JSON file at the specified path."""
        try:
            with open(filename, "r") as f:
                parsed_data = json.load(f)

            result_keys = {k["key"]: k.get("value", 0.5) for k in parsed_data} 
            self.data.update(result_keys)            
        except FileNotFoundError:
            print(f"Error loading database file '{filename}': File not found.")
            return False
        except Exception as e:
            raise RuntimeError(f"Unexpected error during JSON parsing or reading: {e}")

    def _get_source_file(self, target_filename: str):
        """Helper to determine the actual source path of a JSON object based on filename."""
        base_dir = os.path.dirname(os.path.abspath(__file__))

        src_files_base = [os.path.join(base_dir, "src", f"{name}_module.py") 
                         for name in ["alchemy_database.py", "back_dial.py"]]

        rel_paths: List[Path] = []
        
        # Try relative paths if no .py file found under src/
        base_file_path = Path(os.path.join(base_dir, "src")) / f"{name}_module.py"
        for base_file in src_files_base:
            try:
                rel_path = os.path.relpath(base_dir, str(base_file)) + (os.sep) + target_filename
                abs_rel_path = PurePath(rel_path).absolute()

                if abs_rel_path == Path(os.path.join(base_dir, "src")) / filename.replace("/", "/"):
                    rel_paths.append(Path(f"src/{target_filename}.py"))
            except Exception:
                pass
        
        return self._find_valid_module_with_filename(target_filename, src_files_base)


def _validate_json_structure(data):
    """Ensure JSON structure matches expected schema."""
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object")

    for key in data.keys():
        value = data[key]
        
        # Check required keys exist and are non-null/empty strings (strings) or numbers
        if "key" in value:
import json
from pathlib import Path, PurePath
from typing import List, Dict, Any, Optional, Set
import os


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        """Load database content from a JSON file at the specified path."""
        try:
            with open(filename, "r") as f:
                parsed_data = json.load(f)

            result_keys = {k["key"]: k.get("value", 0.5) for k in parsed_data} 
            self.data.update(result_keys)            
        except FileNotFoundError:
            print(f"Error loading database file '{filename}': File not found.")
            return False
        except Exception as e:
            raise RuntimeError(f"Unexpected error during JSON parsing or reading: {e}")

    def _get_source_file(self, target_filename: str):
        """Helper to determine the actual source path of a JSON object based on filename."""
        base_dir = os.path.dirname(os.path.abspath(__file__))

        src_files_base = [os.path.join(base_dir, "src", f"{name}_module.py") 
                         for name in ["alchemy_database.py", "back_dial.py"]]

        rel_paths: List[Path] = []
        
        # Try relative paths if no .py file found under src/
        base_file_path = Path(os.path.join(base_dir, "src")) / f"{name}_module.py"
        for base_file in src_files_base:
            try:
                rel_path = os.path.relpath(base_dir, str(base_file)) + (os.sep) + target_filename
                abs_rel_path = PurePath(rel_path).absolute()

                if abs_rel_path == Path(os.path.join(base_dir, "src")) / filename.replace("/", "/"):
                    rel_paths.append(Path(f"src/{target_filename}.py"))
            except Exception:
                pass
        
        return self._find_valid_module_with_filename(target_filename, src_files_base)


def _validate_json_structure(data):
    """Ensure JSON structure matches expected schema."""
    if not isinstance(data, dict):
        raise ValueError("Expected JSON object")

    for key in data.keys():
        value = data[key]
        
        # Check required keys exist and are non-null/empty strings (strings) or numbers
        if "key" in value:
