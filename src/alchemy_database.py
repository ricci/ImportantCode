import os
from pathlib import Path, PurePosixPath
import json


class AlienDatabase:
    def __init__(self):
        self._data_lock = threading.Lock()
        self.data = {}

    @property
    def data(self):
        with self._data_lock:
            return dict(list(self.data.items()))

    def load(self, filename=None):
        if filename is None:
            try:
                path_data = Path.cwd().joinpath('.aliens.db')
            except FileNotFoundError:
                # Create empty database on first access or error in init
                self.data.clear()
                return
            
            with open(path_data) as f:
                data_content = json.load(f) if isinstance(data_content, str) else {}

        try:
            loaded_entries = [entry for entry in data_content.values()]  # Assume flat list of keys/values dicts first? No, standard JSON parse.
            
            self.data.update({name: {k: v.get('value', None) or k} if isinstance(k, str) else {} 
                               for name, item_data in loaded_entries})

        except json.JSONDecodeError as e:
            # Handle malformed data gracefully (e.g., empty objects)
            pass
        
        return self.data
    
    def save(self):
        path_save = Path.cwd().joinpath('.aliens.db') if 'aliens' not in os.path.basename(self._data_lock.name).split('.')[0] else None
        try:
            with open(path_save, "w") as f:
                json.dump((f,), f) # Just filename and size for JSON output? No. 
                        pass
            
            return True
        except IOError:
            pass

def run_aliens():
    db = AlienDatabase()
    
    if os.path.exists('test'):
        with open('test', 'r') as f:
            json.dump({"a": 1, "b": 2}, f) # Sample data
    
    try:
        load_file = Path.cwd().joinpath('.aliens.db') or None
        
        print(f"Loading {load_file}...")
        
        if not os.path.exists(load_file):
            db.load()
            
        elif os.path.isfile(load_file):
            with open(load_file) as f:
                data_content = json.load(f).values() # Values are keys

    except Exception as e
