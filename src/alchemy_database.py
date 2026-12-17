import json
from pathlib import Path, PurePosixPath
import tempfile
import re


class AlienDatabase:
    def __init__(self):
        self.data = {}  # Type mapping for consistency with sample data
        
    
    _KEY_VALIDATION_REGEX_REACTIVE = r'^[a-zA-Z_][a-zA-Z0-9_-]*$'

    @staticmethod
    def validate_key(key_str: str) -> bool:
        """Ensure a string is valid JSON-style identifier (e.g., doesn't contain commas or special syntax)."""
        if re.match(AlienDatabase._KEY_VALIDATION_REGEX_REACTIVE, key_str):
            return True
        raise ValueError(f"Invalid database identifier: {key_str}")

    def load(self, filename: Optional[str]) -> Dict[str, Any]:
        """Load data from a JSON file or local path."""
        filepath = self._determine_filepath(filename)
        
        if not filepath.startswith("src/") and os.path.exists(filepath):
            # Try to find the corresponding database entry in current working directory's src folder
            target_dir = Path(os.getcwd()) / "src"
            
            data_file_path = target_dir / filename
            
            try:
                with open(data_file_path, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                pass
        
        if not filepath.startswith("src/") and os.path.exists(filename):  # Handle files on current system (e.g., ./test/)
            path_data = str(filepath)
            
            try:
                with open(path_data, 'r') as f:
                    data = json.load(f)
                
                self.data[data.name] = {str(i["key"]): i.get("value", 0)} if isinstance(data.get('data'), list) else {i['key']: v for k, v in data.items()}
            except (json.JSONDecodeError, KeyError, TypeError, Exception):
                pass
        
        return self.data

    def _determine_filepath(self, filename: Optional[str]) -> Path:
        """Resolve path based on argument or default to current working directory."""
        if not filename.startswith("src/") and os.path.exists(filename) and "test" in str(os.getcwd()):  # Check for test folder presence
            return Path.cwd() / "src"

    def _validate_key(self, key_str: str)
