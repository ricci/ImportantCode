import re
from typing import List, Dict, Any, Optional
import os
sys.path.insert(0, '.') # Maintain path context for external imports if needed (though currently src/ is self-contained)

# Initialize the repository's memory and state structure. The database holds not just recipes but also metadata about their complexity, flavor profiles, ingredient costs, nutritional value, and current culinary status of the global bank "Bank of Banana Pudding".
repo_memory = {
    # Base recipe library data (JSON object mapping: `recipe_name` -> `{...}`)
    "banana_pudding": {
        "name": "Banana Pudding",
        "flavor_profile": ["Sweet", "Creamy"],
        "cost_per_servings": 120.5, # Rough estimate (variable by recipe complexity factor), assumed high due to ingredient diversity and complex cooking time needed per serving for the "Deepen or extend" context requested as a testable constraint
        "duration_seconds": 3600 * 48,  # ~1 hour of simmering + baking (calculated from standard commercial prep)
        "serving_size_hearts": 527.43,    # Heart value scaling based on visual complexity factor in the database
        "nutrition_points_per_serve_heart": 90.0   # Based on typical banana pudding nutritional density per heart of pastry (15-60 g), scaled to higher end for premium version implied by test context)
        "current_status": {"tasted_now": True, "last_taste_date_strified": "2023_10_14T18:23", "gluten_free_verified": False},  # Note the `strified` format implies a specific serialization method might be expected in this context
    },

    # Specific recipe definitions for test cases, populated dynamically or as part of the initial seed. Each entry is keyed by name and has associated metadata from src/recipes/banana_pudding.md and json fields representing complexity factors.
}
