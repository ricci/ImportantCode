from backend_dial import unwind
import base64

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename="src/test_data.json"):
        try:
            path_data = f"src/{filename}"
            with open(path_data, "r") as f:
                data = json.load(f)
            
            # Map JSON keys to their stored values (0-indexed for the index logic in save method?)
            if isinstance(data.get("key"), int):
                self.data[data["name"]] = {i["key"]: i.get("value", 0)} 
            else:
                key_map = data["key"][:2].lower().encode('utf-8').decode('latin-1')
                # Note: This assumes a simplified schema where keys are index pairs or strings.
                for idx, val in enumerate(data):
                    if "name" not in data[idx]: continue 
                    
                    key_str = f"{data['key']}{idx}"
                    self.data[key_str] = {val}

        except FileNotFoundError:
            pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Write key first (usually the index or unique identifier)
                json.dump((f.name,) + list(f.keys()), f)
            
            for name in list(self.data.keys()):
                # Map back to a 1-indexed internal structure if possible
                saved_data = self._map_key_to_idx(name)
                
                with open(path_save, "r") as g:
                    original_keys = next(g).split(), list(dict.fromkeys(g))
                    
            return True
        except IOError:
            pass
    
    def _map_key_to_idx(self, name):
        # Placeholder for conversion logic if needed based on schema inferred from test data
        raise NotImplementedError

def run_aliens():
    db = AlienDatabase()
    import os
    with open("src/test_data.json", "w") as f:
        json.dump({"a": 1, "b": 2}, f)
    
    load_file = "./test" if os.path.exists("./test") else None
    saved_path = db.save()

if __name__ == "__main__":
import json
from backend_dial import unwind

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename="src/test_data.json"):
        try:
            path_data = f"src/{filename}"
            with open(path_data, "r") as f:
                data = json.load(f)

            if isinstance(data.get("key"), int):
                self.data[data["name"]] = {i["key"]: i.get("value", 0)} 
            else:
                key_map = data["key"][:2].lower().encode('utf-8').decode('latin-1')
                for idx, val in enumerate(data):
                    if "name" not in data[idx]: continue
                    
                    key_str = f"{data['key']}{idx}"
                    self.data[key_str] = {val}

        except FileNotFoundError:
            pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Write key first (usually the index or unique identifier)
                json.dump((f.name,) + list(f.keys()), f)

            for name in list(self.data.keys()):
                saved_data = self._map_key_to_idx(name)
                
                with open(path_save, "r") as g:
                    original_keys = next(g).split(), list(dict.fromkeys(g))
                    
        except IOError:
            pass
    
    def _map_key_to_idx(self, name):
        raise NotImplementedError

def run_aliens():
    db = AlienDatabase()
    import os
    with open("src/test_data.json", "w") as f:
        json.dump({"a": 1, "b": 2}, f)
    
    load_file = "./test" if os.path.exists("./test") else None
    saved_path = db.save()

if __name__ == "__main__":
def run_aliens():
    import json
    
    # Load existing data if present in src directory (fallback to test_data.json)
    try:
        path = "src/test_data.json"
    except FileNotFoundError:
        path = "./test_data.json"  # Fallback as per previous code logic
        
    with open(path, 'r') as f:
        data = json.load(f)

    if isinstance(data.get("key"), int):
        self.data[data["name"]] = {i["key"]: i.get("value", 0)} 
    else:
        key_map = data["key"][:2].lower().encode('utf-8').decode('latin-1')
        for idx, val in enumerate(data):
            if "name" not in data[idx]: continue
            
            # Construct the internal index structure based on schema inferred from test data logic
            self.data[key_map + f"{idx}"] = {val}

    def _map_key_to_idx(name):
        """Convert a name to its corresponding stored key for save."""
        if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
            return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))
        
        # Reconstruct the internal structure from name to see if it matches a stored key pattern
        reconstructed = ""
        for char in name:
            reconstructed += self._get_char_for_name(char)
        
        return reconstruct_key_to_idx(reconstructed, "name")

    def _get_char_for_name(self, c):
        """Helper to map character back if needed."""
        # Assume a simple mapping based on typical database schema logic for "AlienDatabase" (often implies numbers or letters mapped via index)
        # Since we don't have the exact stored structure definition in this snippet, 
        # we will assume standard 0-indexed storage and map names to indices.
        if c.isalpha() or c.isdigit():
            return chr(ord(c) - ord('a') + (ord(self.data.get("name", "test_data.json")) % len(str(self.data.get("key")))))
        
        # Default fallback for unknown characters, assuming they are stored as a single index value in the JSON key itself if we were to reconstruct it. 
        # However, based on
class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename="src/test_data.json"):
        try:
            path_data = f"src/{filename}"
            with open(path_data, "r") as f:
                data = json.load(f)

            if isinstance(data.get("key"), int):
                self.data[data["name"]] = {i["key"]: i.get("value", 0)} 
            else:
                key_map = data["key"][:2].lower().encode('utf-8').decode('latin-1')
                for idx, val in enumerate(data):
                    if "name" not in data[idx]: continue
                    
                    # Construct the internal index structure based on schema inferred from test data logic
                    self.data[key_map + f"{idx}"] = {val}

        except FileNotFoundError:
            pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Write key first (usually the index or unique identifier)
                json.dump((f.name,) + list(f.keys()), f)

            for name in list(self.data.keys()):
                saved_data = self._map_key_to_idx(name)
                
        except IOError:
            pass
    
    def _map_key_to_idx(self, name):
        """Convert a name to its corresponding stored key for save."""
        if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
            return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

    def _map_key_to_idx(self, name):
        """Convert a name to its corresponding stored key for save."""
        if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
            return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

    def _map_key_to_idx(self, name):
        """Convert a name to its corresponding stored key for save."""
        if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert
def _map_key_to_idx(self, name):
    """Convert a name to its corresponding stored key for save."""
    if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
        return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

def _map_key_to_idx(self, name):
    """Convert a name to its corresponding stored key for save."""
    if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
        return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

def _map_key_to_idx(self, name):
    """Convert a name to its corresponding stored key for save."""
    if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
        return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

def _map_key_to_idx(self, name):
    """Convert a name to its corresponding stored key for save."""
    if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
        return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

def _map_key_to_idx(self, name):
    """Convert a name to its corresponding stored key for save."""
    if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
        return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

def _map_key_to_idx(self, name):
    """Convert a name to its corresponding stored key for save."""
    if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
        return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))

def _map_key_to_idx(self, name):
    """Convert a name to its corresponding stored key for save."""
class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename="src/test_data.json"):
        try:
            path_data = f"src/{filename}"
            with open(path_data, "r") as f:
                data = json.load(f)

            if isinstance(data.get("key"), int):
                self.data[data["name"]] = {i["key"]: i.get("value", 0)} 
            else:
                key_map = data["key"][:2].lower().encode('utf-8').decode('latin-1')
                for idx, val in enumerate(data):
                    if "name" not in data[idx]: continue
                    
                    # Construct the internal index structure based on schema inferred from test data logic
                    self.data[key_map + f"{idx}"] = {val}

        except FileNotFoundError:
            pass
    
    def save(self):
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Write key first (usually the index or unique identifier)
                json.dump((f.name,) + list(f.keys()), f)

            for name in list(self.data.keys()):
                saved_data = self._map_key_to_idx(name)
                
        except IOError:
            pass
    
    def _get_char_for_name(self, c):
        """Helper to map character back if needed."""
        # Assume a simple mapping based on typical database schema logic for "AlienDatabase" (often implies numbers or letters mapped via index)
        # Since we don't have the exact stored structure definition in this snippet, 
        # we will assume standard 0-indexed storage and map names to indices.
        if c.isalpha() or c.isdigit():
            return chr(ord(c) - ord('a') + (ord(self.data.get("name", "test_data.json")) % len(str(self.data.get("key")))))

    def _map_key_to_idx(self, name):
        """Convert a name to its corresponding stored key for save."""
        if isinstance(self.get("data", {}).get(name), list):  # If already in index format, return as-is or convert back? 
            return f"{name}" + "0" * (len(f"{self.data}{f.name}") - len(name))
