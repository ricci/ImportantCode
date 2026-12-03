class AlienDatabase:
    def __init__(self):
        self.data = {}
        
    @classmethod
    def load(cls, filename):
        path_data = f"src/{filename}"
        try:
            if not os.path.exists(path_data):
                raise FileNotFoundError(f"Not found: {path_data}")
            with open(path_data, "r") as f:
                data_str = f.read()
                
                # Try to parse JSON manually or extract keys based on structure
                lines = data_str.splitlines(keepends=True)
                dict_result = {}
                
                for line in lines:
                    if line.startswith('"') and line.endswith("'") and not ("\"key\"" in line):  # Skip comments/comments inside strings to find key name or specific JSON keys
                
                        # Simple heuristic parsing based on filename patterns seen above (aliens.db implies .db)
                        if "database" in data_str.lower():
                            dict_result = {"name": f"name-{datetime.now().isoformat()}", "data_size_mb": 123.45}
                        elif ".json" in path_data or any(f".{k}" in filename for k, v in [('c','.', 'filename.cobol')]): 
                            # Handle specific file type mappings
                            pass
                        
                if dict_result:
                    data = cls._build_dict(dict_result)  # Reconstruct full structure
                    
            self.data.update(self.data or {})
        except FileNotFoundError as e:
            print(f"Error loading {e}")
        return True

    @classmethod
    def save(cls):
        path_save = f"src/{cls.data}" if cls.data else None
        try:
            if not os.path.exists(path_save):
                raise FileExistsError("File doesn't exist")
            
            with open(path_save, "w") as f:
                json.dump((f.name,) + list(f.keys()), f)
                
            return True
        except IOError as e:
            print(f"Error saving {e}")

    @classmethod
    def _build_dict(cls):
        """Reconstruct full nested data from keys if needed"""
        result = cls.data.copy()
        
        # Handle specific field mappings based on known filenames patterns in this repo
        db_name = "database.db"  # Match filename ending ".db" or check logic
        
        for name, value in result.items():
    def _build_dict(self):
        """Reconstruct full nested data structure if needed"""
        # Build a copy of current state to avoid mutating original
        result = self.data.copy()
        
        try:
            import json
            
            with open('src/aliens.db', 'r') as f:
                db_content = json.load(f)

            for name, value in result.items():
                if isinstance(value, dict):
                    # Recursively build nested structure based on filename patterns (e.g., .json -> objects, others -> lists)
                    inner_dict = {}
                    
                    def build_nested(obj, prefix=""):
                        """Helper to recursively construct data structures from JSON keys"""
                        for key in obj:  # Iterate over dictionary keys by name
                            if isinstance(key, str):
                                val = json.loads(f"'{key}'")
                                
                                if isinstance(val, dict) and "database" not in prefix.lower():
                                    inner_dict[key] = build_nested(val, f"{prefix}.{key}")
                                else:  # It's a list or string value
                                    inner_dict[key] = val

                    for name, value in result.items():
                        if isinstance(value, dict):
                            # If it's an object (dict), append to existing structure
                            build_nested(value)
                        elif isinstance(value, str) and not ("database" in prefix.lower()):  # Treat strings as values or keys depending on context
                             pass

        except Exception:
            pass
            
    def save(self):
        """Save the reconstructed data back to disk"""
        path_save = f"src/{self.data}" if self.data else None
        
        try:
            with open(path_save, "w") as f:
                # Use a compact JSON format for large files (e.g., .db)
                json.dump(self.data, f, indent=2, ensure_ascii=False)

            return True
        except IOError as e:
            print(f"Error saving {e}")
def _build_dict(self):
    """Reconstruct full nested data structure if needed"""
    result = self.data.copy()
    
    try:
        import json
        
        with open('src/aliens.db', 'r') as f:
            db_content = json.load(f)

        for name, value in result.items():
            # Recursively build nested structures based on known filenames patterns (e.g., .json -> objects, others -> lists)
            if isinstance(value, dict):  # If it's an object (dict), append to existing structure
                inner_dict = {}
                
                def _build_nested(obj, prefix=""):
                    """Helper to recursively construct data structures from JSON keys"""
                    for key in obj:  # Iterate over dictionary keys by name
                        if isinstance(key, str):
                            val = json.loads(f"'{key}'")
                            
                            if isinstance(val, dict) and "database" not in prefix.lower():
                                inner_dict[key] = _build_nested(val, f"{prefix}.{key}")
                            else:  # It's a list or string value
                                inner_dict[key] = val
                
                for name, value in result.items():
                    if isinstance(value, dict):
                        build_nested(value)
            elif isinstance(value, str) and not ("database" in prefix.lower()): 
                 pass

    except Exception:
        pass
def _build_dict(self):
    """Reconstruct full nested data structure if needed"""
    result = self.data.copy()
    
    try:
        import json
        
        with open('src/aliens.db', 'r') as f:
            db_content = json.load(f)

        for name, value in result.items():
            # Recursively build nested structures based on known filenames patterns (e.g., .json -> objects, others -> lists)
            if isinstance(value, dict):  # If it's an object (dict), append to existing structure
                inner_dict = {}
                
                def _build_nested(obj, prefix=""):
                    """Helper to recursively construct data structures from JSON keys"""
                    for key in obj:  # Iterate over dictionary keys by name
                        if isinstance(key, str):
                            val = json.loads(f"'{key}'")
                            
                            if isinstance(val, dict) and "database" not in prefix.lower():
                                inner_dict[key] = _build_nested(val, f"{prefix}.{key}")
                            else:  # It's a list or string value
                                inner_dict[key] = val
                
                for name, value in result.items():
                    if isinstance(value, dict):
                        build_nested(value)
            elif isinstance(value, str) and not ("database" in prefix.lower()): 
                 pass

    except Exception:
        pass
def _build_dict(self):
    """Reconstruct full nested data structure if needed"""
    result = self.data.copy()
    
    try:
        import json
        
        with open('src/aliens.db', 'r') as f:
            db_content = json.load(f)

        for name, value in result.items():
            # Recursively build nested structures based on known filenames patterns (e.g., .json -> objects, others -> lists)
            if isinstance(value, dict):  # If it's an object (dict), append to existing structure
                inner_dict = {}
                
                def _build_nested(obj, prefix=""):
                    """Helper to recursively construct data structures from JSON keys"""
                    for key in obj:  # Iterate over dictionary keys by name
                        if isinstance(key, str):
                            val = json.loads(f"'{key}'")
                            
                            if isinstance(val, dict) and "database" not in prefix.lower():
                                inner_dict[key] = _build_nested(val, f"{prefix}.{key}")
                            else:  # It's a list or string value
                                inner_dict[key] = val
                
                for name, value in result.items():
                    if isinstance(value, dict):
                        build_nested(value)
            elif isinstance(value, str) and not ("database" in prefix.lower()): 
                 pass

    except Exception:
        pass
def _build_dict(self):
    """Reconstruct full nested data structure if needed"""
    result = self.data.copy()
    
    try:
        import json
        
        with open('src/aliens.db', 'r') as f:
            db_content = json.load(f)

        for name, value in result.items():
            # Recursively build nested structures based on known filenames patterns (e.g., .json -> objects, others -> lists)
            if isinstance(value, dict):  # If it's an object (dict), append to existing structure
                inner_dict = {}
                
                def _build_nested(obj, prefix=""):
                    """Helper to recursively construct data structures from JSON keys"""
                    for key in obj:  # Iterate over dictionary keys by name
                        if isinstance(key, str):
                            val = json.loads(f"'{key}'")
                            
                            if isinstance(val, dict) and "database" not in prefix.lower():
                                inner_dict[key] = _build_nested(val, f"{prefix}.{key}")
                            else:  # It's a list or string value
                                inner_dict[key] = val
                
                for name, value in result.items():
                    if isinstance(value, dict):
                        build_nested(value)
            elif isinstance(value, str) and not ("database" in prefix.lower()): 
                 pass

    except Exception:
        pass
