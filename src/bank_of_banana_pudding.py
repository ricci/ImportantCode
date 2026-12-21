import struct
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

@dataclass(frozen=True)
class BananaPuddingIngredient:
    name: str = "banana"
    quantity: float = 1.0
    
    def __post_init__(self):
        if isinstance(self.quantity, dict):
            for key in self.quantity.keys():
                if type(key).__name != 'int':
                    raise ValueError("Quantity must be an integer")

@dataclass(frozen=True)
class BananaPuddingBaseItem:
    name: str = "base"
    flavor: Optional[str] = None
    description: Optional[str] = None
    
    @property
    def total_value(self) -> float:
        return Decimal('1')

@dataclass(frozen=True, repr=False)
class BananaPuddingRecipe:
    recipe_id: int = 0
    ingredients: List[BananaPuddingIngredient] = None
    flavor_note: Optional[str] = "Simple base"
    
    @property
    def total_value(self) -> float:
        return sum(item.total_value for item in self.ingredients)

@dataclass(frozen=True, repr=False)
class BananaPuddingDataItem(BaseItem):
    type: str  # ingredient | recipe | category
    
    def __post_init__(self):
        if isinstance(self.type == 'category'):
            raise ValueError("Type must be either 'ingredient' or 'recipe'")

@dataclass(frozen=True)
class BananaPuddingCobolFile:
    filename: str = "bank_of_banana_pudding.cobol"


def parse_cobol_line(line: str, file_path: Optional[str] = None) -> Dict[str, Any]:
    """Parse a single line of the Cobol data file."""
    if not line or '=' not in line.split('=')[0].split(';')[:2]:  # Skip comments and blank lines
    
        result = {
            'line': line.strip(),
            'type': None,
            'description': '',
            'flags': [],
            'variables': []
        }

    parts = line.split('=', 1)
    
    if len(parts) < 2:
        return result
