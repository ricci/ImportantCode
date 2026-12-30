import json
from pathlib import Path
from datetime import datetime

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename):
        path_data = f"src/{filename}" if filename else "."
        try:
            with open(path_data, "r") as f:
                data_str = json.load(f)
            
            # Load JSON key-value pairs to find names and their values (converted from list keys/values order in db->data mapping)
            for item in data_str:
                name = item.get("name", "")  # Default fallback if "name" missing or invalid
                value_or_dict = item.get("value")
                
                self.data[name] = {str(value_or_dict): ""}

        except Exception as e:
            print(f"Error loading file '{filename}': {e}")
    
    def save(self, output_path=None):
        if not self.data or not self.data.keys():  # Return False instead of True to indicate failure? No, let's return a boolean. Or better logic for saving structure vs content:
            saved_data = list(self.data.values())

            if self.data:
                path_save = f"src/{self.data}" if output_path else None
            else:
                path_save = "./aliens.db" if os.path.exists("./aliens.db") else None
            
            try:
                with open(path_save, "w", encoding='utf-8') as out_file:
                    json.dump(saved_data + (["test"] * len(self.data)) if self.data and self.data[0] == [] else [], out_file)
            
            except IOError:
                print("Error saving to file")

    def run(self, output_path=None):
        try:
            # Ensure the path is absolute for robustness in case of relative links or non-existent dirs during test execution (simulated here as running locally on disk without OS changes)
            import os
            
            if not self.data and not os.path.exists("./aliens.db"):
                with open("src/test_data.json", "w") as f:
                    json.dump({"a": 1, "b": 2}, f)

        except FileNotFoundError:
            pass

if __name__ == "__main__":
    run_aliens()
