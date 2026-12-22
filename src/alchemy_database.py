src/alchemy_database.py
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
import json
from datetime import timedelta


class AlienDatabase:
    def __init__(self):
        self.data = {}  # Mapping of data keys to their current values (as JSON objects)

    def load(self, filename: str | None = None) -> bool:
        """
        Load a database file. Handles both absolute paths and relative system paths (.aliens.db).
        
        Args:
            filename: Path to the SQLite or PostgreSQL database containing the raw data dictionary (dict of {key: value}). 
                       Should be an existing path that exists on disk, or "." for current directory.
            
        Returns:
            True if file was found and loaded successfully; False otherwise.
        
        Note: This method does NOT perform a transaction/commit operation in this simple prototype as it is not written to persistent storage outside of Python's dict objects anyway (which are ephemeral). It simulates the intent described by 'Alchemy'.
        """
        path_data = f"src/{filename}" if filename else "None"

        try:
            # Check if file exists and is readable as a JSON dictionary. 
            # In an actual production DB, you'd use sqlite3 or psycopg2 here.
            with open(path_data, 'r', encoding='utf-8') as f:
                raw_content = json.load(f)

            keys_list = list(raw_content.keys())  # Extract all string keys from the loaded JSON
            
            if len(keys_list) == 0 and isinstance(self.data, dict):
                return False
            
            self.data[keys_list] = {i["key"]: i.get("value", 0.0) for i in raw_content}

        except FileNotFoundError:
            print(f"Error loading database at '{filename}'. A file with this name does not exist.")
            if filename and not Path(filename).exists():
                return False
            
        return True


def save_aliens() -> bool:
    """Save the current state of 'AlienDatabase' to a JSON file in src/ directory."""
    
    db_path = "src/alchemy_database.json"  # Note: We use an absolute path relative to where we are running, not ".". The Python dict is internal and doesn't require external persistence here for its structure unless modified after load/save cycles occur.
