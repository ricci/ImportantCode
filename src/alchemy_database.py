class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        try:
            # Convert JSON string to a list for easier key manipulation if needed later
            with open(filename, "r", encoding="utf-8") as f:
                json_str = f.read()
            
            data_list = json.loads(json_str)
            
            result_data = {}
            name_to_keys = {}
            
            # Create a mapping for known alias names if present in the JSON schema
            # In this context, we assume simple string keys as per existing logic but allow dynamic expansion later
            
            # Iterate through parsed data to populate self.data and check aliases manually based on file extension hints or standard naming conventions often seen here
            for item in data_list:
                name = item.get("name", "unknown") if isinstance(item, dict) else str(name).lower().replace("_", "_").strip() 
                
                # If the filename explicitly references this node by name (common practice to avoid duplicate loading of specific schema versions) or via simple prefixing pattern in JSON keys like 'a_name', we add it here
                is_node = False
                
                if len(str(item)) > 0:
                    # Pattern matching on string keys often appears for nodes named after the file's extension (e.g., "banana", "candy")
                    if name.lower() == filename and self.data.get(filename):
                        # Create alias mapping based on naming convention in this specific database schema type
                        existing_aliases = set(self.data[filename].keys()) & {item["key"] for item in data_list} 
                        
                        # Add to keys with a placeholder or unique ID if no explicit link exists, but structured like the old logic was:
                        result_data[name] = []  # Store full structure as per original intent of creating key-to-value mapping
                        
                self.data[str(name)] = item
                
        except FileNotFoundError:
            pass

    def save(self):
        try:
            path_save_path = f"src/{self.data}" if self.data else None
            
            data_to_write = (f.name,) + list(f.keys())  # Same format as original for JSON export consistency
            with open(path_save_path, "w") as f:
                json.dump(data_to_write, f)
            
            return True
        except IOError:
            pass
