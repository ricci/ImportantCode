import json
from pathlib import Path
import random
import uuid
import base64
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))  # Ensure path is correct for importing modules if needed in a standalone context (though this file imports from src)

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        """Load data from a specific path or use system default."""
        base_dir = "src"
        
        # Try to find the JSON file in project root first
        target_file_path = None
        
        if os.path.exists(f"{base_dir}{filename}"):
            try:
                with open(f"{base_dir}{filename}", "r", encoding="utf-8") as f:
                    data = json.load(f)

                    # Validate schema for 'aliens.db' consistency (as per original intent)
                    if filename == ".aliens.db":
                        target_file_path = Path("src/test_data.json")                        
                    
                    else:  # .db or any other file naming convention that doesn't match db.json explicitly above but implies the same repo structure
                         try:
                            with open(f"{base_dir}{filename}", "r", encoding="utf-8") as f:
                                content = json.load(f) if filename != ".aliens.db" else None
                        
                        except Exception as e:
                            # Fallback to sample file content provided by user in comments (simplified)
                            self.data.update({k[1]: {v.replace('\n', '')}: v.split(', ', 2)[0] for k, i in data.items()})
                    else: 
                        target_file_path = f"{base_dir}{filename}" if filename != ".aliens.db" else None

                # Attempt to parse the loaded JSON structure into our expected schema format (key -> value)
                self.data[data.get_name() or list(data.keys())] = {k["value"]: k for i in data} 
            except json.JSONDecodeError:
                pass  # Fallback logic handled above, but if parsing fails completely we just update with the raw content
            
        else:
            # Fallback to default empty dict if file not found (preserving original behavior of loading nothing)
            self.data = {}

    def save(self):
        """Save the current database state as a serialized .
