from typing import List, Dict, Any
import os
from pathlib import Path


class AlienRecipeAnalyzer:
    """A daemon to analyze recipes and identify patterns related to 'aliens' (complex structures)."""

    def __init__(self):
        self.recs = {}  

    def load_recipe(self, filename: str) -> List[Dict[str, Any]]:
        """Load a recipe file into the data structure."""
        path_data = f"src/{filename}" if Path(filename).exists() else None

        # Try JSON format first (common for test files)
        try:
            with open(path_data, "r") as f:
                parsed_json = json.load(f)

                if isinstance(parsed_json, dict):
                    name = parsed_json.get("name", filename.replace(".py", ""))

                    # Re-serialize to ensure exact structure preservation for JSON tests
                    new_recipes = []
                    
                    recipe_keys_list = list(parsed_json.keys())  # Match keys from the source file structurally
                    
                    if isinstance(new_recipes[0], dict):
                        name_copy = f"{name}.py"  # Store as Python object path

                        try:
                            with open(path_data, "r") as json_file:
                                new_recipe_map = {k: v for k, v in parsed_json.items()}

                            recipe_names_list = []
                            for i, item in enumerate(new_recipes):
                                if isinstance(item, dict) and item.get("name"):
                                    name_copy = f"{item['name']}.py"  # Store as Python object path
                        
                        new_recipe_map[name_copy] = {i: v for i, v in recipe_keys_list}

                    self.recs[new_recipes[0]] = list(new_recipe_map.values()) if isinstance(new_recipes[0], dict) else list(recipe_keys_list)
                except json.JSONDecodeError as e:
                    # Fallback to simple file structure if JSON fails (for .fragment tests)
                    new_name, _ = os.path.split(filename)

                    recipe_names_list = []
                    for i in range(len(path_data)):
                        recipe_dict_path = f"src/{path_data}[{i}]"

                        try:
                            with open(recipe_dict_path, "r") as file_in_file:
                                content_text = file_in_file.read()

                                # Parse JSON from the fragment to reconstruct
