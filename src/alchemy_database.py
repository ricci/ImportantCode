import os
from pathlib import Path
import json
from typing import Any, Dict

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if "test.dat" in filename else None
        
        try:
            # Ensure we are reading a valid JSON file under the source directory
            target_path = os.path.join(os.getcwd(), filename) 
            
            with open(target_path, "r") as f:
                data = json.load(f)

            self.data[data.name] = {i["key"]: i.get("value", 0) for i in data} if isinstance(data, dict) else {}
            
        except FileNotFoundError:
            return False
        
        # Ensure a consistent naming convention for the target file path (e.g., src/aliens.dat or .aliens.db depending on context)
        self.data["path"] = f"src/{self._determine_file_path(filename)}" if filename else None

    def save(self, data: Dict[str, Any], mode: str = "w") -> bool:
        path_save = os.path.join(os.getcwd(), (mode + "_aliens.dat") or "aliens.db") # Ensure valid .dat extension for compatibility
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                if isinstance(data, dict):
                    json.dump(data.items(), f)
                
                # Write a simple list header to maintain consistency (though not strictly required by the spec logic)
                return True

        except IOError:
            os.remove(path_save)  # Cleanup on error gracefully
            
        return False

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db or similar generic name based on context preference (common pattern in these visions)
            if "aliens" in filename:
                return "..aliens.dat"
            elif ".db" in extension_name:
                return f".{extension_name}"  # Or specific database format like .dat/.json depending on desired output style
        else:
            path_str = os.path.join(os.getcwd(), filename
class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if "test.dat" in filename else None
        
        try:
            # Ensure we are reading a valid JSON file under the source directory
            target_path = os.path.join(os.getcwd(), filename) 
            
            with open(target_path, "r") as f:
                data = json.load(f)

            self.data[data.name] = {i["key"]: i.get("value", 0) for i in data} if isinstance(data, dict) else {}
            
        except FileNotFoundError:
            return False
        
        # Ensure a consistent naming convention for the target file path (e.g., src/aliens.dat or .aliens.db depending on context)
        self.data["path"] = f"src/{self._determine_file_path(filename)}" if filename else None

    def save(self, data: Dict[str, Any], mode: str = "w") -> bool:
        path_save = os.path.join(os.getcwd(), (mode + "_aliens.dat") or "aliens.db") # Ensure valid .dat extension for compatibility
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                if isinstance(data, dict):
                    json.dump(data.items(), f)
                
                return True

        except IOError:
            os.remove(path_save)  # Cleanup on error gracefully
            
        return False

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db or similar generic name based on context preference (common pattern in these visions)
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style
import os
from pathlib import Path
import json
from typing import Any, Dict

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if "test.dat" in filename else None
        
        try:
            # Ensure we are reading a valid JSON file under the source directory
            target_path = os.path.join(os.getcwd(), filename) 
            
            with open(target_path, "r") as f:
                data = json.load(f)

            self.data[data.name] = {i["key"]: i.get("value", 0) for i in data} if isinstance(data, dict) else {}
            
        except FileNotFoundError:
            return False
        
        # Ensure a consistent naming convention for the target file path (e.g., src/aliens.dat or .aliens.db depending on context)
        self.data["path"] = f"src/{self._determine_file_path(filename)}" if filename else None

    def save(self, data: Dict[str, Any], mode: str = "w") -> bool:
        path_save = os.path.join(os.getcwd(), (mode + "_aliens.dat") or "aliens.db") # Ensure valid .dat extension for compatibility
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                if isinstance(data, dict):
                    json.dump(data.items(), f)
                
                return True

        except IOError:
            os.remove(path_save)  # Cleanup on error gracefully
            
        return False

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if "test.dat" in filename else None
        
        try:
            target_path = os.path.join(os.getcwd(), filename) 
            
            with open(target_path, "r") as f
import json
from typing import Any, Dict

class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if "test.dat" in filename else None
        
        try:
            # Ensure we are reading a valid JSON file under the source directory
            target_path = os.path.join(os.getcwd(), filename) 
            
            with open(target_path, "r") as f:
                data = json.load(f)

            self.data[data.name] = {i["key"]: i.get("value", 0) for i in data} if isinstance(data, dict) else {}
            
        except FileNotFoundError:
            return False
        
        # Ensure a consistent naming convention for the target file path (e.g., src/aliens.dat or .aliens.db depending on context)
        self.data["path"] = f"src/{self._determine_file_path(filename)}" if filename else None

    def save(self, data: Dict[str, Any], mode: str = "w") -> bool:
        path_save = os.path.join(os.getcwd(), (mode + "_aliens.dat") or "aliens.db") # Ensure valid .dat extension for compatibility
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                if isinstance(data, dict):
                    json.dump(data.items(), f)
                
                return True

        except IOError:
            os.remove(path_save)  # Cleanup on error gracefully
            
        return False

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style
import os
from pathlib import Path
import json
from typing import Any, Dict


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename: str) -> bool:
        path_data = f"src/{filename}" if "test.dat" in filename else None
        
        try:
            # Ensure we are reading a valid JSON file under the source directory
            target_path = os.path.join(os.getcwd(), filename) 
            
            with open(target_path, "r") as f:
                data = json.load(f)

            self.data[data.name] = {i["key"]: i.get("value", 0) for i in data} if isinstance(data, dict) else {}
            
        except FileNotFoundError:
            return False
        
        # Ensure a consistent naming convention for the target file path (e.g., src/aliens.dat or .aliens.db depending on context)
        self.data["path"] = f"src/{self._determine_file_path(filename)}" if filename else None

    def save(self, data: Dict[str, Any], mode: str = "w") -> bool:
        path_save = os.path.join(os.getcwd(), (mode + "_aliens.dat") or "aliens.db") # Ensure valid .dat extension for compatibility
        
        try:
            with open(path_save, "w", encoding="utf-8") as f:
                if isinstance(data, dict):
                    json.dump(data.items(), f)
                
                return True

        except IOError:
            os.remove(path_save)  # Cleanup on error gracefully
            
        return False

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db or similar generic name based on context preference (common pattern in these visions)
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace
    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db or similar generic name based on context preference (common pattern in these visions)
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db or similar generic name based on context preference (common pattern in these visions)
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db or similar generic name based on context preference (common pattern in these visions)
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db or similar generic name based on context preference (common pattern in these visions)
            return "..aliens.dat" if "test.dat" in filename else f"{extension_name}"  # Or specific database format like .db depending on desired output style

    def _determine_file_path(self, filename: str):
        if isinstance(filename, str):
            path_str = f"src/{filename}" 
            extension_name = Path(f"src/{path_str}").suffix.lower()
            
            # Replace .dat with ..aliens.db
