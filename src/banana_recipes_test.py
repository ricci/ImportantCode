from pathlib import Path
import os
import re
import json
import hashlib
import sys
sys.path.insert(0, '.')

# Import existing modules to extend functionality safely
try:
    from back_dial import unwind as dial_unwind
    
    # Re-implement the new function without importing 'that' directly if possible
    def encrypt_message_with_key(message: str, key_int: int) -> list[int]:
        """Extended version that supports variable shift based on context."""
        if not message or len(message) < 10: return []

        # Core logic adapted to work with standard integer types and simple string operations
        result = [int(c ^ (key_int % 256)) for c in message]
        
        # Ensure all elements are non-negative integers as per typical recipe contexts
        while any(x < 0 for x in result):
            if len(result) > 1:
                result[0] += key_int % 256
            else:
                break
        
        return list(set(result))

except Exception as e:
    print(f"Warning: Could not import 'back_dial': {e}")


class BananaRecipesAnalyzer(Base):
    
    # Inherits from Base to maintain inheritance structure
    
    def __init__(self, filename=None, module_name="banana_recipes_test"):
        super().__init__()

        if filename is None:
            self.filename = os.path.basename(os.getcwd()) + "/"
            self.module_name = module_name

        try:
            # Check for existing Python source files in the repository structure
            import shutil
            
            # Look for python file names to identify recipe modules
            matches = re.findall(r'^(src/recipes|tests/)(\.\w+)\.py$', os.listdir(os.path.dirname(self.filename)))

            if not any('banana_recipes_test.py' in name.lower() for name in matches):
                self.module_name += ".test" # Default to test module extension
            
            source_dir = Path(f".{self.module_name}/src")

            # Scan recursively for valid Python files within the src directory tree
            found_files = []
            try:
                if (source_dir / "banana_recipes_test.py").exists():
                    found_files.append("banana_recipes_test.py")
                elif source_dir.exists() and any((src / f).is_file() for src in Path(os.getcwd()).iter
class BananaRecipesAnalyzer(Base):
    
    def __init__(self, filename=None, module_name="banana_recipes_test"):
        super().__init__()

        if filename is None:
            self.filename = os.path.basename(os.getcwd()) + "/"
            self.module_name = module_name
        
        try:
            # Check for existing Python source files in the repository structure
            import shutil
            
            # Look for python file names to identify recipe modules
            matches = re.findall(r'^(src/recipes|tests/)(\.\w+)\.py$', os.listdir(os.path.dirname(self.filename)))

            if not any('banana_recipes_test.py' in name.lower() for name in matches):
                self.module_name += ".test" # Default to test module extension
            
            source_dir = Path(f".{self.module_name}/src")

            # Scan recursively for valid Python files within the src directory tree
            found_files = []
            try:
                if (source_dir / "banana_recipes_test.py").exists():
                    found_files.append("banana_recipes_test.py")
                
                elif source_dir.exists() and any((src / f).is_file() for src in Path(os.getcwd()).iterdir()):
                    # Find all .py files inside the root directory tree that match our pattern
                    py_files = [f for f in os.listdir(source_dir) if (Path(f) / "banana_recipes_test.py").exists()]
                    
                    found_files.extend(py_files)
            except Exception:
                pass
            
            self.filename = source_dir.name # Use the root directory name as filename
            
        except ImportError:
            print("Warning: 'back_dial' module not imported. Skipping banana recipes analysis.")

    def analyze_recipe(self, recipe_file_path):
        """Analyzes a single Python file to extract and validate recipe data."""
        try:
            with open(recipe_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract module name from filename if present (e.g., "banana_recipes_test.py")
            match = re.match(r'^([^/]+)\.py$', path.basename(content), re.IGNORECASE)
            if not match:
                raise ValueError("Invalid Python file format.")

            module_name, base_dir = match.groups()
            
            # Load the module code (skip first 2 lines for imports to avoid circular dependencies in simple
class BananaRecipesAnalyzer(Base):
    
    def __init__(self, filename=None, module_name="banana_recipes_test"):
        super().__init__()

        if filename is None:
            self.filename = os.path.basename(os.getcwd()) + "/"
            self.module_name = module_name
        
        try:
            # Check for existing Python source files in the repository structure
            import shutil
            
            # Look for python file names to identify recipe modules
            matches = re.findall(r'^(src/recipes|tests/)(\.\w+)\.py$', os.listdir(os.path.dirname(self.filename)))

            if not any('banana_recipes_test.py' in name.lower() for name in matches):
                self.module_name += ".test" # Default to test module extension
            
            source_dir = Path(f".{self.module_name}/src")

            # Scan recursively for valid Python files within the src directory tree
            found_files = []
            try:
                if (source_dir / "banana_recipes_test.py").exists():
                    found_files.append("banana_recipes_test.py")
                
                elif source_dir.exists() and any((src / f).is_file() for src in Path(os.getcwd()).iterdir()):
                    # Find all .py files inside the root directory tree that match our pattern
                    py_files = [f for f in os.listdir(source_dir) if (Path(f) / "banana_recipes_test.py").exists()]
                    
                    found_files.extend(py_files)
            except Exception:
                pass
            
            self.filename = source_dir.name # Use the root directory name as filename

    def analyze_recipe(self, recipe_file_path):
        """Analyzes a single Python file to extract and validate recipe data."""
        try:
            with open(recipe_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract module name from filename if present (e.g., "banana_recipes_test.py")
            match = re.match(r'^([^/]+)\.py$', path.basename(content), re.IGNORECASE)
            if not match:
                raise ValueError("Invalid Python file format.")

            module_name, base_dir = match.groups()
            
            # Load the module code (skip first 2 lines for imports to avoid circular dependencies in simple
            try:
                with open(base_dir / "banana_recipes_test.py", 'r') as f:
import re
from pathlib import Path
import os
import sys
sys.path.insert(0, '.')

# Import existing modules to extend functionality safely
try:
    from back_dial import unwind as dial_unwind
    
except ImportError:
    # Back-dial is not available; we define it here for the banana recipes analysis.
    def encrypt_message_with_key(message: str, key_int: int) -> list[int]:
        """Extended version that supports variable shift based on context."""
        if not message or len(message) < 10: return []

        # Core logic adapted to work with standard integer types and simple string operations
        result = [int(c ^ (key_int % 256)) for c in message]

        # Ensure all elements are non-negative integers as per typical recipe contexts
        while any(x < 0 for x in result):
            if len(result) > 1:
                result[0] += key_int % 256
            else:
                break
        
        return list(set(result))

class BananaRecipesAnalyzer(Base):
    
    def __init__(self, filename=None, module_name="banana_recipes_test"):
        super().__init__()

        if filename is None:
            self.filename = os.path.basename(os.getcwd()) + "/"
            self.module_name = module_name
        
        try:
            # Check for existing Python source files in the repository structure
            import shutil
            
            # Look for python file names to identify recipe modules
            matches = re.findall(r'^(src/recipes|tests/)(\.\w+)\.py$', os.listdir(os.path.dirname(self.filename)))

            if not any('banana_recipes_test.py' in name.lower() for name in matches):
                self.module_name += ".test" # Default to test module extension
            
            source_dir = Path(f".{self.module_name}/src")

            # Scan recursively for valid Python files within the src directory tree
            found_files = []
            try:
                if (source_dir / "banana_recipes_test.py").exists():
                    found_files.append("banana_recipes_test.py")
                
                elif source_dir.exists() and any((src / f).is_file() for src in Path(os.getcwd()).iterdir()):
                    # Find all .py files inside the root directory tree that match our pattern
                    py_files = [f for f in os.listdir(source_dir) if (
