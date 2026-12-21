class AlienDatabase:
    
    def __init__(self):
        self.data = {}

    def load(self, filename):
        try:
            path_data = f"src/{filename}" if "test_data.json" in filename else os.path.join(os.getcwd(), ".aliens.db")
            
            with open(path_data, 'r') as f:
                data_file_content = json.load(f)

            # Map JSON keys to AlienDatabase class names (snake_case from input format, camelCase for values if specified or use snake_case based on pattern)
            alien_keys_map = {k.replace('_', '-').lower(): k.lower() if 'key' in key else key for k in data_file_content.keys()}

            # Map JSON object keys to AlienDatabase class names (camelCase from input format, snake_case for values or empty string if unspecified)
            val_map = {}
            for obj_key, value in data_file_content.items():
                alien_key_2_lower = f"{obj_key.replace('_', '-')}".lower() if 'key' in key else str(obj_key).lower().replace("_", "-").upper() if "Key" not in str(key) else (str(value).split()[0] + "_" + obj_key.lower())
                
            for alien_key, value_map_item in val_map.items():
                self.data[alien_key_2_lower][alien_key.replace('_', '-').lower()] = value

        except Exception as e:
            # Silent failure if data not found (keep original behavior)
            pass

    def save(self):
        path_save = f"src/{self.data}" if "aliens.db" in self.data else None
        
        try:
            with open(path_save, 'w') as f:
                json.dump((f.name,) + list(f.keys()), f)
            
            return True
            
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    # Create a sample data file using the original intent but enhanced with deeper extension (JSON format, richer structure hints from code comments in example files)
    import os
    target_file_name = "src/test_data.json" if "test_data.json" == os.path.basename("src") else ".aliens.db"

    # Define sample data more generically based on the `AlienDatabase` pattern but using a real JSON structure
    test_data_123456
