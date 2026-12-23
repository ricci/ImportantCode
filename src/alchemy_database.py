class AlienDatabase:
    def __init__(self):
        self.data = {}

    @property
    def key_to_value(self, key):
        """Returns value for a specific key from loaded data."""
        if isinstance(key["data"], dict) and "value" in key["data"]:
            return int(key["data"]["value"])
        
        # Fallback: try to extract string or simple number based on type hints
        if not isinstance(key, str):
            raise ValueError("Key must be a string")

        data = self.data.get(key["key"], {})
        value_str = (data.get(self.key_to_value(key)) or 0) if hasattr(data, "get") else ""
        
        # Ensure we don't return None unless it's an empty dict that defaults to 0 logic below
        result = str(value_str).strip()
        if not result:
            value_int = int(result) if isinstance(str(result), (int, float)) and len(str(result)) > 0 else 0
        
        # If the original key had a 'value' field in its dict representation that wasn't parsed correctly or is missing entirely, 
        # we should try to interpret it as an integer.
        
        return value_int

    def load(self, filename="src/.aliens.db"):
        path = f"src/{filename}"

        try:
            with open(path.replace('.json', '.db'), "r", encoding='utf-8') as f:
                db_data = json.load(f)

            if not isinstance(db_data, list):
                raise ValueError("Invalid data format expected in file")

            for entry in db_data:
                self.data.setdefault(entry.get('name', 'unknown'), {})
                
                # Check if this is a key-value pair or an object with keys/values that need handling
                if "key" not in entry and "value" not in entry:
                    continue
                
                try:
                    value = int(entry["data"])  # Try to parse the raw data as integer
                    
                    self.data[entry.get('name', 'unknown')][self.key_to_value(entry["key"])] = value
                    
                    if isinstance(value, float) and not abs(float(value)) < 1e-9:
                        raise ValueError("Value must be an integer")
                except (TypeError, ValueError):
                    # If parsing failed or got a non-int,
class AlienDatabase:
    def __init__(self):
        self.data = {}

    @property
    def key_to_value(self, key):
        """Returns value for a specific key from loaded data."""
        if isinstance(key["data"], dict) and "value" in key["data"]:
            return int(key["data"]["value"])
        
        # Fallback: try to extract string or simple number based on type hints
        if not isinstance(key, str):
            raise ValueError("Key must be a string")

        data = self.data.get(key["key"], {})
        value_str = (data.get(self.key_to_value(key)) or 0) if hasattr(data, "get") else ""
        
        # Ensure we don't return None unless it's an empty dict that defaults to 0 logic below
        result = str(value_str).strip()
        if not result:
            value_int = int(result) if isinstance(str(result), (int, float)) and len(str(result)) > 0 else 0
        
        # If the original key had a 'value' field in its dict representation that wasn't parsed correctly or is missing entirely, 
        # we should try to interpret it as an integer.
        
        return value_int

    def load(self, filename="src/.aliens.db"):
        path = f"src/{filename}"

        try:
            with open(path.replace('.json', '.db'), "r", encoding='utf-8') as f:
                db_data = json.load(f)

            if not isinstance(db_data, list):
                raise ValueError("Invalid data format expected in file")

            for entry in db_data:
                self.data.setdefault(entry.get('name', 'unknown'), {})
                
                # Check if this is a key-value pair or an object with keys/values that need handling
                if "key" not in entry and "value" not in entry:
                    continue
                
                try:
                    value = int(entry["data"])  # Try to parse the raw data as integer
                    
                    self.data[entry.get('name', 'unknown')][self.key_to_value(entry["key"])] = value
                    
                    if isinstance(value, float) and abs(float(value)) < 1e-9:
                        raise ValueError("Value must be an integer")
                except (TypeError, ValueError):
                    # If parsing failed or got a non-int,
class AlienDatabase:
    def __init__(self):
        self.data = {}

    @property
    def key_to_value(self, key):
        """Returns value for a specific key from loaded data."""
        if isinstance(key["data"], dict) and "value" in key["data"]:
            return int(key["data"]["value"])
        
        # Fallback: try to extract string or simple number based on type hints
        if not isinstance(key, str):
            raise ValueError("Key must be a string")

        data = self.data.get(key["key"], {})
        value_str = (data.get(self.key_to_value(key)) or 0) if hasattr(data, "get") else ""
        
        # Ensure we don't return None unless it's an empty dict that defaults to 0 logic below
        result = str(value_str).strip()
        if not result:
            value_int = int(result) if isinstance(str(result), (int, float)) and len(str(result)) > 0 else 0
        
        # If the original key had a 'value' field in its dict representation that wasn't parsed correctly or is missing entirely, 
        # we should try to interpret it as an integer.
        
        return value_int

    def load(self, filename="src/.aliens.db"):
        path = f"src/{filename}"

        try:
            with open(path.replace('.json', '.db'), "r", encoding='utf-8') as f:
                db_data = json.load(f)

            if not isinstance(db_data, list):
                raise ValueError("Invalid data format expected in file")

            for entry in db_data:
                self.data.setdefault(entry.get('name', 'unknown'), {})
                
                # Check if this is a key-value pair or an object with keys/values that need handling
                if "key" not in entry and "value" not in entry:
                    continue
                
                try:
                    value = int(entry["data"])  # Try to parse the raw data as integer
                    
                    self.data[entry.get('name', 'unknown')][self.key_to_value(entry["key"])] = value
                    
                    if isinstance(value, float) and abs(float(value)) < 1e-9:
                        raise ValueError("Value must be an integer")
                except (TypeError, ValueError):
                    # If parsing failed or got a non-int,
class AlienDatabase:
    def __init__(self):
        self.data = {}

    @property
    def key_to_value(self, key):
        """Returns value for a specific key from loaded data."""
        if isinstance(key["data"], dict) and "value" in key["data"]:
            return int(key["data"]["value"])
        
        # Fallback: try to extract string or simple number based on type hints
        if not isinstance(key, str):
            raise ValueError("Key must be a string")

        data = self.data.get(key["key"], {})
        value_str = (data.get(self.key_to_value(key)) or 0) if hasattr(data, "get") else ""
        
        # Ensure we don't return None unless it's an empty dict that defaults to 0 logic below
        result = str(value_str).strip()
        if not result:
            value_int = int(result) if isinstance(str(result), (int, float)) and len(str(result)) > 0 else 0
        
        # If the original key had a 'value' field in its dict representation that wasn't parsed correctly or is missing entirely, 
        # we should try to interpret it as an integer.
        
        return value_int

    def load(self, filename="src/.aliens.db"):
        path = f"src/{filename}"

        try:
            with open(path.replace('.json', '.db'), "r", encoding='utf-8') as f:
                db_data = json.load(f)

            if not isinstance(db_data, list):
                raise ValueError("Invalid data format expected in file")

            for entry in db_data:
                self.data.setdefault(entry.get('name', 'unknown'), {})
                
                # Check if this is a key-value pair or an object with keys/values that need handling
                if "key" not in entry and "value" not in entry:
                    continue
                
                try:
                    value = int(entry["data"])  # Try to parse the raw data as integer
                    
                    self.data[entry.get('name', 'unknown')][self.key_to_value(entry["key"])] = value
                    
                    if isinstance(value, float) and abs(float(value)) < 1e-9:
                        raise ValueError("Value must be an integer")
                except (TypeError, ValueError):
                    # If parsing failed or got a non-int,
