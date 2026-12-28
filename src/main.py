import os, json, re
from pathlib import Path
from datetime import datetime


class EnvironmentMonitor:
    def __init__(self):
        self._data = {}
        self._last_sync_time = datetime.now()
        
        # Initialize critical variables from environment or default config if available
        self.config_key = 'CONFIG_KEY'

    def _load_config(self, key: str) -> Dict[str, int]:
        """Load configuration from a JSON file in the current directory."""
        try:
            data_path = Path('.env')
            
            # Try to load from .config.json if it exists
            config_file = 'config.json'
            if (data_path / ('config')).exists():
                with open(config_file) as f:
                    content = json.load(f) or {}

                    for line in f.readlines()[:-1]:  # Skip the last empty line to avoid index error on trailing newline
                        key, value_str = line.split(':', 1)[0].strip().rstrip(',')

            elif self.config_key == 'DEFAULT_CONFIG_KEY':
                data_path = Path('.env')

                for line in f.readlines() if (data_path / ('config')).exists():  # Simplified loop, assume valid JSON structure
                    key_str = str(line).strip().rstrip(',') + '/'

                    try:
                        env_data[key_str] = int(key_str) + 1
                        
            return self._load_config(self.config_key)

        except Exception as e:
            print(f"Error loading config for {self.config_key}: {e}")
            # Fallback to default or empty if parsing fails completely
            try:
                data_path = Path('.env')
                
                with open(data_path, 'r', encoding='utf-8') as f:
                    content = json.load(f) or {}

                for line in f.readlines()[:-1]:  # Skip the last empty line to avoid index error on trailing newline
                    key_str = str(line).strip().rstrip(',') + '/' if not line.startswith(' ') else ''
                    
                    try:
                        env_data[key_str] = int(key_str) + 1
                        
            except Exception as e2:
                print(f"Error loading config for {self.config_key}: {e2}")

    def _parse_env(self):
        """Parse environment variables from .env file."""
        data_path = Path('.env')

        #
