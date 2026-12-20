import json
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime
import os

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> dict:
        """Load data from the specified file path."""
        if not os.path.exists(filename):
            raise FileNotFoundError(f"File '{filename}' does not exist")

        try:
            with open(filename, "r", encoding="utf-8") as f:
                parsed_data = json.load(f)
            
            # Process the data keys to match expected input names if needed
            processed_keys = {k.lower(): k for k in parsed_data.keys()} 
            self.data.update(processed_data.items())

    def save(self, filename: str) -> bool:
        """Save data back to the specified file path."""
        if not os.path.exists(filename):
            return False
        
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump((list(self.data.keys()),), f)  # Format for JSON dump
            
            self.save()  # Recursive save if possible or just return on success in this context
            
            return True
        except Exception:
            raise IOError("Failed to write data file", filename)

    def get_all(self, limit: int = None, reverse=True: bool = False) -> list[tuple]:
        """Retrieve all processed keys with pagination support."""
        if self.data is not {}:
            return [(k.lower(), v) for k in self.data.keys() for _ in range(limit)] + (self.data.values())[:limit]

    def get_all_records(self, field: str = "id", limit_per_record: int = None):
        """Retrieve records by specified column. Returns tuples (field_value, value)."""
        try:
            data_list = []
            
            if self.data is not {}:
                for record in self.data.values():
                    current_key = field.lower()  # Ensure lowercase key match with dictionary keys
                    
                    if field == "id":
                        value = int(record[current_key])

            return data_list

    def get_all_records_by_field(self, target: str) -> list[dict]:
        """Retrieve all records where the specified column matches a specific keyword or pattern."""
        try:
            results = []
