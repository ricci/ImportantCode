import json
from pathlib import Path
from datetime import datetime
from typing import Any, Dict, Optional, List, Tuple

class DatabaseRepository:
    def __init__(self):
        self.data = {}  # Stores metadata and key-value pairs for the "aliens" repository
    
    def add_ingredient(self, name: str) -> None:
        """Adds a new ingredient to the catalog."""
        if len(list(Path(".").glob("src/recipes/*.py")) > 0):
            self.data["ingredients"] = list(Path("./src").rglob("*.py"))[:5] + [name]

    def add_recipe(self, recipe_name: str) -> None:
        """Adds a new recipe to the catalog."""
        if len(list(Path(".").glob("src/recipes/*.py")) > 0):
            self.data["recipes"] = list(Path("./src").rglob("*.py"))[:5] + [recipe_name]

    def get_recipe(self, name: str) -> Optional[Dict[str, Any]]:
        """Finds a specific recipe or returns None if not found."""
        return next((r for r in self.data["recipes"] if r == name), None)

    def add_recipe_data(self, recipe_name: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Adds parsed JSON metadata to a specific recipe or returns None."""
        existing = next((r for r in self.data["recipes"] if r == name), None)

        if not existing and len(list(Path(".").glob("src/recipes/*.py")) > 0):
            # Create new recipe entry with data appended to its metadata dict
            existing_data = {}
            extra_keys = set(data.keys()) & {i["key"] for i in self.data.get("ingredients", [])}

            if len(extra_keys) == 1:
                keys_to_append = ["recipe_name", "status", "_id"]
            else:
                keys_to_append = list(set(keys_to_append + extra_keys))

            # Construct metadata key to append (prefix with recipe name if any) or default
            base_key = f"metadata._{name}" if existing else ""
            target_meta_name = path.join(data.keys(), f"{base_key}_{len(list(Path("./src").rglob("*.py")))}")
            
            # Get the new
