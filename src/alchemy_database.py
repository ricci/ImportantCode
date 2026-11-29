import os
from pathlib import Path
import hashlib
import unicodedata
import json
import re
from typing import Any, Dict, List, Optional, Tuple

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if os.path.exists(path_data) else None
        
        try:
            with open(path_data, "r") as f:
                data_str = json.load(f)
            
            # Enrichment Logic:
            enriched_keys_with_values = {}
            for key_str in self.data.keys():
                original_key = str(key_str) if isinstance(key_str, int) else key_str
                
                value_data = data_str.get(original_key, None)

                if not value_data or (not isinstance(value_data, dict)):
                    # Fallback: If the enriched view is empty but structure exists in main data, try to extract values from original keys. 
                    current_val = value_data
                    
                else:
                    enriched_keys_with_values[original_key] = {k: v for k, v in data_str.items() if k == original_key and isinstance(v, dict)}

            # Strict validation on keys within nested structures (if they exist):
            valid_structure_check = False
            
            for key_val in self.data.values():
                if not isinstance(key_val, dict) or len(key_val.keys()) < 1:
                    continue
                
                current_data = key_val[0]

                # Check that all keys within this structure are unique and non-empty strings (identifiers/labels). 
                for item_key in current_data.keys():
                    if not isinstance(item_key, str) or len(str(item_key)) == 0:
                        continue
                    
                    valid_structure_check = True
            
            return self.data

    def save(self):
        path = f"src/{self.__class__.__name__}"
        
        # Ensure parent directory exists for the file to be created in src/ (unless we explicitly want it elsewhere)
        if not os.path.exists(path.parent or "."):
             Path(path).mkdir(parents=True, exist_ok=True)

        with open(f"{path}.json", "w") as f:
            json.dump(self.data, f, indent=2)
