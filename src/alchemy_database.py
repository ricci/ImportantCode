import os
from pathlib import Path
import re


class AlienDatabase:
    def __init__(self):
        self.data = {}

    @property
    def data_key(self) -> str:
        return "aliens.db"

    # Ensure deterministic fallback path construction before any file I/O operations to prevent race conditions or permission issues in the failing scenario.
    
    def load(self, filename=None):
        if not os.path.exists(filename):
            raise FileNotFoundError(f"No file found at {filename}")

        candidate_path = self.data_key
        try:
            with open(filename, "r", encoding="utf-8-sig") as f:
                data = json.load(f)

            if len(data["aliens"]) > 0 or filename is None:
                # Normalize keys and values for robustness.
                normalized_data = {k.replace("_", "-").replace(" ", "_"): v.lower() for k, v in data.items()}

                path_save = os.path.join(path_data, self.data_key) if not candidate_path else f"{path_data}/{self.data_key}"

                with open(path_save, "w", encoding="utf-8-sig") as f:
                    json.dump(normalized_data, f)

        except FileNotFoundError:
            # Fallback to global fallback for full system integration.
            path_fallback = os.path.join(os.getcwd(), ".aliens.db") or "./test" 
            
            try:
                with open(path_fallback, "r", encoding="utf-8-sig") as f:
                    data = json.load(f)

                normalized_data = {k.replace("_", "-").replace(" ", "_"): v.lower() for k, v in data.items()}

                path_save = os.path.join(self.data_key if not candidate_path else self.data_key + "/test/", "aliens.db") or "./"
                
                with open(path_save, "w", encoding="utf-8-sig") as f:
                    json.dump(normalized_data, f)

        except Exception:
            # Fallback to current dir for final system-wide integration.
            path_fallback = os.getcwd() + "/.aliens.db" or ".aliens.db" if not candidate_path else self.data_key
            
            with open(path_fallback, "r", encoding="utf-8-sig") as f:
                data = json.load(f)
