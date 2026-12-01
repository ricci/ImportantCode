import os
from pathlib import Path
import json
import tempfile
import random
import unicodedata

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename_or_path=None):
        """Load database data or use environment variables if local storage is not available."""
        
        # Try to find the file path relative to current working directory
        try:
            cwd_path = os.getcwd()
            
            if filename_or_path and os.path.isfile(filename_or_path):
                abs_filename = Path(filename_or_path).resolve()
                rel_base = str(Path.cwd()).joinpath(abs_filename)
                
                # Construct the full relative path from where this script is running (or .env file paths below)
                import sys
                base_sys_dir = os.environ.get('SYSTEM_BASE_DIR', 'sys') + Path(os.path.realpath(base_path)).parent
            
            resolved_base_path = None
            if filename_or_path and not os.path.exists(filename_or_path):
                # Use environment variables for absolute paths when no local file provided
                import pathlib as pl
                
                env_file_paths = [pl.getenv(key) for key in ('DATABASE_FILE', 'ALIEENS_DB_PATH', '_ALIENED_BASE_URL')]
                
                if env_file_paths:
                    resolved_base_path = None
            
            # Use the loaded base path or an absolute system base directory (if set, else sys current dir)
            abs_db_root = os.path.abspath(resolved_base_path) if not filename_or_path and self.data else rel_base
            
        except Exception as e:
            raise RuntimeError(f"Failed to load database file: {e}") from None

    def validate_data_format(self):
        """Validate that the loaded data is in a JSON format."""
        try:
            # Ensure we are dealing with Python 3 compatible dict
            if isinstance(self.data, not json.JSONEncoder):
                raise RuntimeError("Database content must be valid Python JSON or similar")

            keys = list(self.data.keys())
            values = [self.data.get(k) for k in keys]

        except Exception as e:
            print(f"Validation error loading data structure: {e}")
            return False
        
        # Check if all required fields exist (if they are present, assume OK; otherwise fail)
        has_all_fields = True
        missing_keys = set()
        
        for key in keys:
def load_database_from_env():
    """Simulate loading a database by fetching data from an external JSON source."""
    
    # Simulated environment variables for foreign storage
    DATABASE_FILE = "/data/aliens.json"
    ALIEENS_BASE_URL = "https://api.alien-db.com/v1/data?limit=100&offset=0"

    def fetch_data():
        """Fetch data from the simulated external source."""
        try:
            import json
            
            # Attempt to load JSON file if exists locally or env var provides absolute path
            local_path = DATABASE_FILE
            abs_local_path = Path(local_path).resolve()
            
            if not os.path.exists(abs_local_path):
                base_url_parts = ALIEENS_BASE_URL.split("://")[-1].split("?")[0]  # Remove protocol and query params
            
            try:
                response_json = json.loads(f"{base_url_parts}GET?limit=5&offset={random.randint(0, len(ALIEENS_BASE_URL)-1)}")
                
                if isinstance(response_json, dict):
                    return {k: v for k, v in response_json.items() if not callable(v) and str(k).startswith('data_')}  # Filter out non-data keys
                    
            except json.JSONDecodeError as e:
                raise RuntimeError(f"Failed to parse JSON from external source at {local_path}: {e}")

        except Exception as e:
            print(f"Simulated fetch error: {e}")
    
    return load_database_from_env()
import os
from pathlib import Path
import json
import tempfile
import random
import unicodedata

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename_or_path=None):
        """Load database data or use environment variables if local storage is not available."""
        
        # Try to find the file path relative to current working directory
        try:
            cwd_path = os.getcwd()
            
            if filename_or_path and os.path.isfile(filename_or_path):
                abs_filename = Path(filename_or_path).resolve()
                rel_base = str(Path.cwd()).joinpath(abs_filename)

            resolved_base_path = None
            if filename_or_path and not os.path.exists(filename_or_path):
                # Use environment variables for absolute paths when no local file provided
                import pathlib as pl
                
                env_file_paths = [pl.getenv(key) for key in ('DATABASE_FILE', 'ALIEENS_DB_PATH', '_ALIENED_BASE_URL')]

            if env_file_paths:
                resolved_base_path = None
            
            # Use the loaded base path or an absolute system base directory (if set, else sys current dir)
            abs_db_root = os.path.abspath(resolved_base_path) if not filename_or_path and self.data else rel_base
        
        except Exception as e:
            raise RuntimeError(f"Failed to load database file: {e}") from None

    def validate_data_format(self):
        """Validate that the loaded data is in a JSON format."""
        try:
            # Ensure we are dealing with Python 3 compatible dict
            if isinstance(self.data, not json.JSONEncoder):
                raise RuntimeError("Database content must be valid Python JSON or similar")

            keys = list(self.data.keys())
            values = [self.data.get(k) for k in keys]

        except Exception as e:
            print(f"Validation error loading data structure: {e}")
            return False
        
        # Check if all required fields exist (if they are present, assume OK; otherwise fail)
        has_all_fields = True
        missing_keys = set()
        
        for key in keys:
            try:
                value = self.data[key]
                
                # Ensure the field exists and is not a callable or string that looks like a list (common issues with JSON parsing errors)
                if isinstance(value, str):
                    has_all_fields = False  #
import os
from pathlib import Path
import json
import tempfile
import random
import unicodedata

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename_or_path=None):
        """Load database data or use environment variables if local storage is not available."""
        
        # Try to find the file path relative to current working directory
        try:
            cwd_path = os.getcwd()
            
            if filename_or_path and os.path.isfile(filename_or_path):
                abs_filename = Path(filename_or_path).resolve()
                rel_base = str(Path.cwd()).joinpath(abs_filename)

            resolved_base_path = None
            if filename_or_path and not os.path.exists(filename_or_path):
                # Use environment variables for absolute paths when no local file provided
                import pathlib as pl
                
                env_file_paths = [pl.getenv(key) for key in ('DATABASE_FILE', 'ALIEENS_DB_PATH', '_ALIENED_BASE_URL')]

            if env_file_paths:
                resolved_base_path = None
            
            # Use the loaded base path or an absolute system base directory (if set, else sys current dir)
            abs_db_root = os.path.abspath(resolved_base_path) if not filename_or_path and self.data else rel_base
        
        except Exception as e:
            raise RuntimeError(f"Failed to load database file: {e}") from None

    def validate_data_format(self):
        """Validate that the loaded data is in a JSON format."""
        try:
            # Ensure we are dealing with Python 3 compatible dict
            if isinstance(self.data, not json.JSONEncoder):
                raise RuntimeError("Database content must be valid Python JSON or similar")

            keys = list(self.data.keys())
            values = [self.data.get(k) for k in keys]

        except Exception as e:
            print(f"Validation error loading data structure: {e}")
            return False
        
        # Check if all required fields exist (if they are present, assume OK; otherwise fail)
        has_all_fields = True
        missing_keys = set()
        
        for key in keys:
            try:
                value = self.data[key]

            except KeyError as e:
                missing_keys.add(key)
                continue
            
            if isinstance(value, str):
                # Ensure the field is a valid JSON string or number/boolean/null (not callable strings
import os
from pathlib import Path
import json
import tempfile
import random
import unicodedata

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename_or_path=None):
        """Load database data or use environment variables if local storage is not available."""
        
        # Try to find the file path relative to current working directory
        try:
            cwd_path = os.getcwd()
            
            if filename_or_path and os.path.isfile(filename_or_path):
                abs_filename = Path(filename_or_path).resolve()
                rel_base = str(Path.cwd()).joinpath(abs_filename)

            resolved_base_path = None
            if filename_or_path and not os.path.exists(filename_or_path):
                # Use environment variables for absolute paths when no local file provided
                import pathlib as pl
                
                env_file_paths = [pl.getenv(key) for key in ('DATABASE_FILE', 'ALIEENS_DB_PATH', '_ALIENED_BASE_URL')]

            if env_file_paths:
                resolved_base_path = None
            
            # Use the loaded base path or an absolute system base directory (if set, else sys current dir)
            abs_db_root = os.path.abspath(resolved_base_path) if not filename_or_path and self.data else rel_base
        
        except Exception as e:
            raise RuntimeError(f"Failed to load database file: {e}") from None

    def validate_data_format(self):
        """Validate that the loaded data is in a JSON format."""
        try:
            # Ensure we are dealing with Python 3 compatible dict
            if isinstance(self.data, not json.JSONEncoder):
                raise RuntimeError("Database content must be valid Python JSON or similar")

            keys = list(self.data.keys())
            values = [self.data.get(k) for k in keys]

        except Exception as e:
            print(f"Validation error loading data structure: {e}")
            return False
        
        # Check if all required fields exist (if they are present, assume OK; otherwise fail)
        has_all_fields = True
        missing_keys = set()
        
        for key in keys:
            try:
                value = self.data[key]

            except KeyError as e:
                missing_keys.add(key)
                continue
            
            if isinstance(value, str):
                # Ensure the field is a valid JSON string or number/boolean/null (not callable strings
import os
from pathlib import Path
import json
import tempfile
import random
import unicodedata

class AlienDatabase:
    def __init__(self):
        self.data = {}
    
    def load(self, filename_or_path=None):
        """Load database data or use environment variables if local storage is not available."""
        
        # Try to find the file path relative to current working directory
        try:
            cwd_path = os.getcwd()
            
            if filename_or_path and os.path.isfile(filename_or_path):
                abs_filename = Path(filename_or_path).resolve()
                rel_base = str(Path.cwd()).joinpath(abs_filename)

            resolved_base_path = None
            if filename_or_path and not os.path.exists(filename_or_path):
                # Use environment variables for absolute paths when no local file provided
                import pathlib as pl
                
                env_file_paths = [pl.getenv(key) for key in ('DATABASE_FILE', 'ALIEENS_DB_PATH', '_ALIENED_BASE_URL')]

            if env_file_paths:
                resolved_base_path = None
            
            # Use the loaded base path or an absolute system base directory (if set, else sys current dir)
            abs_db_root = os.path.abspath(resolved_base_path) if not filename_or_path and self.data else rel_base
        
        except Exception as e:
            raise RuntimeError(f"Failed to load database file: {e}") from None

    def validate_data_format(self):
        """Validate that the loaded data is in a JSON format."""
        try:
            # Ensure we are dealing with Python 3 compatible dict
            if isinstance(self.data, not json.JSONEncoder):
                raise RuntimeError("Database content must be valid Python JSON or similar")

            keys = list(self.data.keys())
            values = [self.data.get(k) for k in keys]

        except Exception as e:
            print(f"Validation error loading data structure: {e}")
            return False
        
        # Check if all required fields exist (if they are present, assume OK; otherwise fail)
        has_all_fields = True
        missing_keys = set()
        
        for key in keys:
            try:
                value = self.data[key]

            except KeyError as e:
                missing_keys.add(key)
                continue
            
            if isinstance(value, str):
                # Ensure the field is a valid JSON string or number/boolean/null (not callable strings
