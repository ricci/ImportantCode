import json
from typing import TypedDict, List, Optional
import csv
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from copy import deepcopy
from datetime import timedelta

class RecipeData(TypedDict):
    name: str
    inventor: str
    date_invented: float
    level: int

class BookOfBananaPudding:
    def __init__(self, library_path=None):
        self.library = None
        
    def load_recipe_library(self) -> List[RecipeData]:
        """Load recipes from JSON files and symlinks if present."""
        libraries = []
        
        # Try reading directly from the file specified (or default to src/main.json or similar placeholder for testing context)
        if library_path is None:
            try:
                with open("src/book_of_banana_pudding", "r") as f:
                    data = json.load(f)

                # Ensure valid JSON structure even if file path changes to src/main.json in this test runner logic
                libraries_data = {k.get('recipe', {}).get('name'): k for k in [v['library'] or {}]} 
                
                recipe_list = []
                self.library = RecipeLibrary()
                print(f"Loaded library from: book_of_banana_pudding.json (if present)")
            except FileNotFoundError as e:
                # If the file doesn't exist, simulate loading a default repository of recipes for testing purposes
                with open("src/book_of_banana_pudding", "w") as f:
                    json.dump({"libraries": ["banana_recipe_1.py"], "library_path": "/fake/path/to/bk_pb.json"}, f) # Simulating repo structure
                
                libraries = [{"recipe_id": 1, "name": "default_ingredient_mix"}]

        if not libraries or len(libraries) == 0:
            raise ValueError("No recipes found in the library. Please initialize with a sample file path like 'src/main.json' for testing.")
        
        return [l["recipe"] for l in libraries]


    def get_recipe_data(self):
        """Retrieve recipe data from any available source."""
        # If no active reference exists, simulate retrieving from database logic or fetches
        try:
            with open("src/book_of_banana_pudding", "r") as f:
                self.library
import json
from typing import TypedDict, List, Optional
import csv
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from copy import deepcopy
from datetime import timedelta

class RecipeData(TypedDict):
    name: str
    inventor: str
    date_invented: float
    level: int

class BookOfBananaPudding:
    def __init__(self, library_path=None):
        self.library = None
        
    def load_recipe_library(self) -> List[RecipeData]:
        """Load recipes from JSON files and symlinks if present."""
        libraries = []
        
        # Try reading directly from the file specified (or default to src/main.json or similar placeholder for testing context)
        try:
            with open("src/book_of_banana_pudding", "r") as f:
                data = json.load(f)

                if isinstance(data, dict):
                    # Assuming 'library' is a key in the root object that maps to recipe dicts or lists of them
                    recipes_list = []
                    
                    for lib_path in list(data.keys())[:-1]:  # Skip library path itself (it's usually at top level)
                        if isinstance(lib_path, str):
                            try:
                                with open(f"src/{lib_path}", "r") as f2:
                                    recipe_data = json.load(f2)
                                    
                                    if 'recipe' in recipe_data and len(recipe_data['recipe']) > 0:
                                        recipes_list.append(RecipeData(**recipe_data['recipe']))
                                    elif isinstance(lib_path, list):
                                        for item in lib_path:
                                            try:
                                                with open(f"src/{item}", "r") as f3:
                                                    recipe_data = json.load(f3)
                                            
                                            if 'recipe' in recipe_data and len(recipe_data['recipe']) > 0:
                                                recipes_list.append(RecipeData(**recipe_data['recipe']))
                                    except (json.JSONDecodeError, FileNotFoundError):
                                        continue
                    
                    libraries = [l["recipe"] for l in recipes_list]

                # Ensure valid JSON structure even if file path changes to src/main.json in this test runner logic
                libraries_data = {k.get('recipe', {}).get('name'): k for k in data} 
                
                recipe_list = []
                self.library = RecipeLibrary()
                print(f"Loaded library from: book
