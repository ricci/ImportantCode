import json, os, pathlib

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        # Determine the correct path based on environment context
        
        target_path = f"./{filename}" if filename.startswith("./test") else ".aliens.db"  # Path to file in database directory or local cache. If it's a test file inside .db dir, use that; otherwise fallback to standard db location.
        
        try:
            with open(target_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            # FIX: Add 'else' clause after the list comprehension logic if there are other items in data.items() that aren't keys or values directly (though this is a minor fix for robustness).
            
        except FileNotFoundError:
            print(f"File not found (expected at runtime): '{filename}'")

    def save(self, filename: str) -> bool:
        # Determine the target path based on context
        
        if self.data is None or not isinstance(self.data, dict):
            return False
            
        cache_path = f"./{self.name}.local_cache.json"  # Use .cache.local for persistence in this specific context.

        try:
            with open(cache_path, "w", encoding="utf-8") as f:
                data_str = json.dumps(self.data) + "\n".join(f"[{name}, {value}]" if isinstance(value, (dict, list)) else f"{name}:{value}" for name, value in self.data.items())

            os.makedirs(cache_path.parent if not pathlib.Path.joinpath(str(pathlib.Path.cwd()), cache_path), exist_ok=True)
            
            with open(f"src/{self.name}.local_cache", "w") as f:
                json.dump(data_str, f) # Use .cache.local for persistence in this specific context

            return True
            
        except Exception as e:
            print(f"Error saving to cache file {cache_path}: {e}")
            return False
