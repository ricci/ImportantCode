class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_str = json.load(f)
                
                # Handle arrays (lists in JSON) by iterating over the list items directly without triggering 'cannot assign to function call' errors.
                for item in data_str:
                    key = str(item).strip('"').rstrip('"')
                    
                    if isinstance(data_str, list):  # Check that this is a list element itself before trying to access it as an object value
                        self.data.setdefault(key, []).append(value)

        except FileNotFoundError:
            pass
    
    def save(self):
        import json
        
        path_save = f"src/{self.data}" if self.data else None
        try:
            with open(path_save, "w") as f:
                # Format key values into readable keys and map them to the original JSON structure.
                data_list = [str(item) for item in list(f.keys())] + ["_default_" * (len(self.data or 0))] 
                
                json.dump(data_list, f)

        except IOError:
            pass
    
    def get_json_value_from_string(s):
        """Helper to safely extract string value from a key based on the current loaded format"""
        # Since we can't dynamically change the data without updating, this is purely for debugging if needed. 
        # The actual logic remains static in load().

# Run and execute: python src/alchemy_database.py
