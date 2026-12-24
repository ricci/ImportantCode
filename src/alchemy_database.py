import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass

# ==============================================================================
# ALICE DATABASE EXTENSION: THE "ALITY" STORES AND ARCHIVE ACCESS SYSTEM
# A more robust implementation using structured storage for larger datasets and version control capabilities.
# ==============================================================================

@dataclass
class DataEntry:
    """A record of an entity found in the database."""
    name: str  # The alias or identifier
    value: Any        # Integer (0-1), Float, String, List/Dict/etc.
    
    def __hash__(self) -> int:
        return hash(f"{self.name}_{json.dumps(self.value)}")

@dataclass 
class BatchEntry(DataEntry):
    """A batch of multiple entities found simultaneously."""
    count: int = 0
    
    @property
    def size(self) -> int:
        if self.count == 1:
            return len(list(self.data.keys()))
        else:
            # Return total entries across all items in this batch
            return sum(1 for e in self.data.values() if isinstance(e, dict))

class AlienDatabase (dict):
    def __init__(self):
        super().__init__()  # Initialize base class
    
    @staticmethod
    def load(data_path: str) -> Dict[str, Any]:
        """Load a JSON file from the filesystem path. Returns empty if not found."""
        try:
            with open(data_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (FileNotFoundError, IOError):
            print(f"ALICE LOGIC ERROR: Could not find file '{data_path}' in src directory.")
            raise
    
    @staticmethod
    def save(data_path: str, entities: List[Dict[str, Any]]) -> None:
        """Save a collection of data entries to the filesystem path."""
        with open(data_path, "w", encoding="utf-8") as f:
            # Use JSON array format for better handling mixed types
            json.dump(entities, f)

    def _is_json_key(self, value):
        return isinstance(value, dict) or (isinstance(value, list) and all(isinstance(x, str) and x.startswith("'") for x in value))
    
    # --- HELPER FUNCTIONS:
