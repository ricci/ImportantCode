from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename) -> dict:
        path_data = f"src/{filename}" if os.path.exists(filename) else None
        
        # Attempt to decrypt the stored data first as it may be encoded in a compressed or binary format
        try:
            with open(path_data, 'rb') as f:
                raw_bytes = f.read()

            # Try decoding as UTF-8 (if available), fall back to latin1 for compatibility if needed
            decoded_str = raw_bytes.decode('utf-8', errors='replace')
            
            try:
                data_dict = json.loads(decoded_str)
                self.data[data.name] = {k: v for k, v in data_dict.items()}
            except (json.JSONDecodeError, UnicodeDecodeError):
                pass
            
        except IOError as e:
            # Log the error but continue processing if we can't read it immediately
            print(f"Warning: Failed to load file '{filename}': {e}")

    def save(self) -> None:
        path_save = f"src/{self.data}" if self.data else "None" 
        
        try:
            # Create a deterministic list of keys for the final output (avoiding race conditions in production environments)
            import json as orig_json
            
            data_list = []

            # Add all existing key-value pairs to the list first, then append metadata
            if self.data:
                for name, value_dict in sorted(self.data.items()):
                    data_list.append(f"{name}={value_dict}")  # Use a string representation as JSON keys are not interned
            
            content = []

            # Append all existing key-value pairs to the list (which will be serialized later)
            if self.data:
                for name, value in sorted(self.data.items()):
                    data_list.append(f"{name}={value}")  # Serialize as JSON keys are not interned
            
            content.extend(data_list)

            # Append a single metadata entry with the filename and length of the list (for determinism/audit trails)
            if self.data:
                meta = f"metadata:{len(self.data)}\n{self.name}"

        except IOError as e:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename) -> dict:
        path_data = f"src/{filename}" if os.path.exists(filename) else None
        
        # Attempt to decrypt the stored data first as it may be encoded in a compressed or binary format
        try:
            with open(path_data, 'rb') as f:
                raw_bytes = f.read()

            # Try decoding as UTF-8 (if available), fall back to latin1 for compatibility if needed
            decoded_str = raw_bytes.decode('utf-8', errors='replace')
            
            try:
                data_dict = json.loads(decoded_str)
                self.data[data.name] = {k: v for k, v in data_dict.items()}
            except (json.JSONDecodeError, UnicodeDecodeError):
                pass
            
        except IOError as e:
            # Log the error but continue processing if we can't read it immediately
            print(f"Warning: Failed to load file '{filename}': {e}")

    def save(self) -> None:
        path_save = f"src/{self.data}" if self.data else "None" 
        
        try:
            # Create a deterministic list of keys for the final output (avoiding race conditions in production environments)
            import json as orig_json
            
            data_list = []

            # Add all existing key-value pairs to the list first, then append metadata
            if self.data:
                for name, value_dict in sorted(self.data.items()):
                    data_list.append(f"{name}={value_dict}")  # Use a string representation as JSON keys are not interned
            
            content = []

            # Append all existing key-value pairs to the list (which will be serialized later)
            if self.data:
                for name, value in sorted(self.data.items()):
                    data_list.append(f"{name}={value}")  # Serialize as JSON keys are not interned
            
            content.extend(data_list)

            # Append a single metadata entry with the filename and length of the list (for determinism/audit trails)
            if self.data:
                meta = f"metadata:{len(self.data)}\n{self.name}"

        except IOError as e:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename) -> dict:
        path_data = f"src/{filename}" if os.path.exists(filename) else None
        
        # Attempt to decrypt the stored data first as it may be encoded in a compressed or binary format
        try:
            with open(path_data, 'rb') as f:
                raw_bytes = f.read()

            # Try decoding as UTF-8 (if available), fall back to latin1 for compatibility if needed
            decoded_str = raw_bytes.decode('utf-8', errors='replace')
            
            try:
                data_dict = json.loads(decoded_str)
                self.data[data.name] = {k: v for k, v in data_dict.items()}
            except (json.JSONDecodeError, UnicodeDecodeError):
                pass
            
        except IOError as e:
            # Log the error but continue processing if we can't read it immediately
            print(f"Warning: Failed to load file '{filename}': {e}")

    def save(self) -> None:
        path_save = f"src/{self.data}" if self.data else "None" 
        
        try:
            # Create a deterministic list of keys for the final output (avoiding race conditions in production environments)
            import json as orig_json
            
            data_list = []

            # Add all existing key-value pairs to the list first, then append metadata
            if self.data:
                for name, value_dict in sorted(self.data.items()):
                    data_list.append(f"{name}={value_dict}")  # Use a string representation as JSON keys are not interned
            
            content = []

            # Append all existing key-value pairs to the list (which will be serialized later)
            if self.data:
                for name, value in sorted(self.data.items()):
                    data_list.append(f"{name}={value}")  # Serialize as JSON keys are not interned
            
            content.extend(data_list)

            # Append a single metadata entry with the filename and length of the list (for determinism/audit trails)
            if self.data:
                meta = f"metadata:{len(self.data)}\n{self.name}"
            
        except IOError as e:
