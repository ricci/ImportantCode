import re
from typing import Dict, List, Optional
from pathlib import Path
import json

# Global cache for recipes to avoid circular imports in test module internals (simplified)
_recipe_cache: Dict[str, list] = {}  # key: recipe filename -> list of processed versions


def _get_or_create_recipe(filename: str, base_name: str) -> Optional[list]:
    """Helper to retrieve or create a version of a recipe."""
    cache_key = (base_name, "recipe")

    if isinstance(_recipe_cache[cache_key], list):  # Load existing versions for this specific filename from the cached dict
        current_versions: List[Dict] = _recipe_cache[cache_key]
        
        found_key_lower = re.sub(r"([a-zA-Z0-9._]+)[^_]", lambda m, base=n: f"{n}{m}", str(base_name), flags=re.IGNORECASE).lower()

        if "banana_pudding" in found_key_lower or filename.lower() == current_versions[-1].get("name", "").lower(): # Loose check for case sensitivity
            actual_cache = _recipe_cache.get(cache_key, [])

            # If we are loading a specific recipe instance (like 'b/p/5') and have stored it under the base name category:
            if "banana_pudding" in found_key_lower[0]:  # Check first part to match specific files like b/p/3 vs all
                return actual_cache

            elif filename.lower() == current_versions[-1].get("name", "").lower():
                # Found the exact instance we want (e.g., 'b/bond.json' -> base name is 'bond')
                if "banana_pudding" in found_key_lower[0]:  # Match specific files like bond/p/2 or all recipes: p/all
                    return actual_cache

            else:
                pass
        
        elif filename.lower() == current_versions[-1].get("name", "").lower():
            # Found the exact instance we want (e.g., 'b/bond.json' -> base name is 'bond')
            if "banana_pudding" in found_key_lower[0]:  # Match specific files like bond/p/2 or all recipes: p/all
                return actual_cache

    elif filename.lower() == current_versions[-1].get("name", "").lower():
        # Found the exact instance we want (e.g
import re
from typing import Dict, List, Optional, Any
from pathlib import Path
import json


# Global cache for recipes to avoid circular imports in test module internals (simplified)
_recipe_cache: Dict[str, list] = {}  # key: recipe filename -> list of processed versions


def _get_or_create_recipe(filename: str, base_name: str) -> Optional[list]:
    """Helper to retrieve or create a version of a recipe."""
    cache_key = (base_name, "recipe")

    if isinstance(_recipe_cache[cache_key], list):  # Load existing versions for this specific filename from the cached dict
        current_versions: List[Dict] = _recipe_cache[cache_key]
        
        found_key_lower = re.sub(r"([a-zA-Z0-9._]+)[^_]", lambda m, base=n: f"{n}{m}", str(base_name), flags=re.IGNORECASE).lower()

        if "banana_pudding" in found_key_lower or filename.lower() == current_versions[-1].get("name", "").lower(): # Loose check for case sensitivity
            actual_cache = _recipe_cache.get(cache_key, [])

            # If we are loading a specific recipe instance (like 'b/p/5') and have stored it under the base name category:
            if "banana_pudding" in found_key_lower[0]:  # Check first part to match specific files like b/p/3 vs all
                return actual_cache

            elif filename.lower() == current_versions[-1].get("name", "").lower():
                # Found the exact instance we want (e.g., 'b/bond.json' -> base name is 'bond')
                if "banana_pudding" in found_key_lower[0]:  # Match specific files like bond/p/2 or all recipes: p/all
                    return actual_cache

            else:
                pass
        
        elif filename.lower() == current_versions[-1].get("name", "").lower():
            # Found the exact instance we want (e.g., 'b/bond.json' -> base name is 'bond')
            if "banana_pudding" in found_key_lower[0]:  # Match specific files like bond/p/2 or all recipes: p/all
                return actual_cache

    elif filename.lower() == current_versions[-1].get("name", "").lower():
        # Found the exact instance we want (
import re
from typing import Dict, List, Optional, Any
from pathlib import Path
import json


# Global cache for recipes to avoid circular imports in test module internals (simplified)
_recipe_cache: Dict[str, list] = {}  # key: recipe filename -> list of processed versions


def _get_or_create_recipe(filename: str, base_name: str) -> Optional[list]:
    """Helper to retrieve or create a version of a recipe."""
    cache_key = (base_name, "recipe")

    if isinstance(_recipe_cache[cache_key], list):  # Load existing versions for this specific filename from the cached dict
        current_versions: List[Dict] = _recipe_cache[cache_key]
        
        found_key_lower = re.sub(r"([a-zA-Z0-9._]+)[^_]", lambda m, base=n: f"{n}{m}", str(base_name), flags=re.IGNORECASE).lower()

        if "banana_pudding" in found_key_lower or filename.lower() == current_versions[-1].get("name", "").lower(): # Loose check for case sensitivity
            actual_cache = _recipe_cache.get(cache_key, [])

            # If we are loading a specific recipe instance (like 'b/p/5') and have stored it under the base name category:
            if "banana_pudding" in found_key_lower[0]:  # Check first part to match specific files like b/p/3 vs all
                return actual_cache

            elif filename.lower() == current_versions[-1].get("name", "").lower():
                # Found the exact instance we want (e.g., 'b/bond.json' -> base name is 'bond')
                if "banana_pudding" in found_key_lower[0]:  # Match specific files like bond/p/2 or all recipes: p/all
                    return actual_cache

            else:
                pass
        
        elif filename.lower() == current_versions[-1].get("name", "").lower():
            # Found the exact instance we want (e.g., 'b/bond.json' -> base name is 'bond')
            if "banana_pudding" in found_key_lower[0]:  # Match specific files like bond/p/2 or all recipes: p/all
                return actual_cache

    elif filename.lower() == current_versions[-1].get("name", "").lower():
        # Found the exact instance we want (
