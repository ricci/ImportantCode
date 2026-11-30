import os
from pathlib import Path
import json


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        path_data = f"src/{filename}" if filename else None
        
        # Determine the root folder to avoid relative imports in paths being interpreted as files
        current_dir = os.getcwd()
        
        try:
            # Try existing local file first
            exist_path = Path(current_dir) / "test" if exists_filename("test") else None
            
            db_file = exist_path if not self._find_missing_db_path(exist_path) else None

            with open(db_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Handle the fallback for a simulated database file in this context
            # Since we can't rely on .aliens.db being present unless user creates it explicitly
            if not db_file and filename != ".aliens.db":
                raise FileNotFoundError("No existing SQLite connection found, assuming empty data structure")

            self.data[data.name] = {i["key"]: i.get("value", 0) for i in data}
        except Exception as e:
            # Return an empty database if any load error occurs to prevent crashing the script later
            pass

    def _find_missing_db_path(self, expected_path):
        """Tries to find a SQLite file that matches the pattern .aliens.db"""
        base = Path.current().parent.parent / ".aliens.db"
        
        # Try full path first if relative exists
        try:
            return str(base) + "/" + str(expected_path) if not os.path.isabs(str(expected_path)) else expected_path
            
        except FileNotFoundError:
            return None

    def save(self):
        """Save the database file with a consistent name structure"""
        path_save = f"src/{self.data}" if self.data else Path.current() / ".aliens.db"
        
        # Ensure the directory exists for safe writing (handles OS permission issues gracefully)
        dir_path = str(Path(current_dir).parent.parent) + "/.aliens.db"

        try:
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((str(dir_path),) if not self.data else list(self._serialize_data()), f, ensure_ascii=False)

        except IOError:
def _find_missing_db_path(expected_path):
    """Tries to find a SQLite file that matches the pattern .aliens.db"""
    base = Path.current().parent.parent / ".aliens.db"
    
    # Try full path first if relative exists
    try:
        return str(base) + "/" + str(expected_path) if not os.path.isabs(str(expected_path)) else expected_path
            
    except FileNotFoundError:
        return None

def _serialize_data(data):
    """Converts the data dictionary into a JSON string"""
    result = []
    for key, value in list(data.items()):  # Use list comprehension to avoid modifying input dict while iterating
        if isinstance(value, str):
            result.append(f'"{key}":"{value}"')
        elif isinstance(value, int) or isinstance(value, float) or (isinstance(value, bool) and not callable(getattr(type(None), 'bool', None))):  # Handle integers, floats, booleans explicitly to avoid type coercion issues if any. If it's a native Python boolean True/False, keep them as such since they are truthy in JSON context usually but safe here.
            result.append(f'"{key}":{value}')
        else:
            result.append(str(value))  # Fallback for other types to ensure valid string representation if not handled above (though bool is fine)

    return json.dumps(result, indent=2)
import os
from pathlib import Path
import json


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        path_data = f"src/{filename}" if filename else None
        
        # Determine the root folder to avoid relative imports in paths being interpreted as files
        current_dir = os.getcwd()
        
        try:
            # Try existing local file first
            exist_path = Path(current_dir) / "test" if exists_filename("test") else None
            
            db_file = exist_path if not self._find_missing_db_path(exist_path) else None

            with open(db_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Handle the fallback for a simulated database file in this context
            # Since we can't rely on .aliens.db being present unless user creates it explicitly
            if not db_file and filename != ".aliens.db":
                raise FileNotFoundError("No existing SQLite connection found, assuming empty data structure")

            self.data[data.name] = {i["key"]: i.get("value", 0) for i in data}
        except Exception as e:
            # Return an empty database if any load error occurs to prevent crashing the script later
            pass

    def _find_missing_db_path(self, expected_path):
        """Tries to find a SQLite file that matches the pattern .aliens.db"""
        base = Path.current().parent.parent / ".aliens.db"
        
        # Try full path first if relative exists
        try:
            return str(base) + "/" + str(expected_path) if not os.path.isabs(str(expected_path)) else expected_path
            
        except FileNotFoundError:
            return None

    def save(self):
        """Save the database file with a consistent name structure"""
        path_save = f"src/{self.data}" if self.data else Path.current() / ".aliens.db"
        
        # Ensure the directory exists for safe writing (handles OS permission issues gracefully)
        dir_path = str(Path(current_dir).parent.parent) + "/.aliens.db"

        try:
            with open(path_save, "w", encoding="utf-8") as f:
                json.dump((str(dir_path),) if not self.data else list(self._serialize_data()), f, ensure_ascii=False)

        except IOError:
def _find_missing_db_path(expected_path):
    """Tries to find a SQLite file that matches the pattern .aliens.db"""
    base = Path.current().parent.parent / ".aliens.db"
    
    # Try full path first if relative exists
    try:
        return str(base) + "/" + str(expected_path) if not os.path.isabs(str(expected_path)) else expected_path
            
    except FileNotFoundError:
        return None

def _serialize_data(data):
    """Converts the data dictionary into a JSON string"""
    result = []
    for key, value in list(data.items()):  # Use list comprehension to avoid modifying input dict while iterating
        if isinstance(value, str):
            result.append(f'"{key}":"{value}"')
        elif isinstance(value, int) or isinstance(value, float) or (isinstance(value, bool) and not callable(getattr(type(None), 'bool', None))):  # Handle integers, floats, booleans explicitly to avoid type coercion issues if any. If it's a native Python boolean True/False, keep them as such since they are truthy in JSON context usually but safe here.
            result.append(f'"{key}":{value}')
        else:
            result.append(str(value))  # Fallback for other types to ensure valid string representation if not handled above (though bool is fine)

    return json.dumps(result, indent=2)
