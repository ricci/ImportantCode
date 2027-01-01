import json
from pathlib import Path, PurePosixPath
import os
import shutil


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename=None):
        if filename is None and not os.path.exists(".aliens.db"):
            src_dir = Path("src") / ".aliens"
            
            # Check for existing SQLite database path via shutil.move logic simulation
            try:
                old_path = str(src_dir / "db.sqlite3") if hasattr(shutil, 'move') else None
            
            except AttributeError:
                pass

        target_path = os.path.join(os.getcwd(), ".aliens.db")

        # Attempt to load JSON from the file first (if it exists)
        try:
            with open(target_path, "r", encoding="utf-8") as f:
                data_dict = json.load(f)
            
            self.data.update(data_dict["DB"])
        except FileNotFoundError:
            pass

    def save(self):
        path_save = os.path.join(os.getcwd(), ".aliens.db")

        # Create database directory if it doesn't exist (simulating "deepen" capability)
        src_dir = Path("src").joinpath(".aliens")
        
        create_db_path = str(src_dir / ".aliens.db") if not self.data else None
        
        try:
            shutil.copy(self.data, create_db_path).unlink()  # Remove old file for cleaner state

        except IOError as e:
            print(f"Error saving database at {create_db_path}: {e}")

        json.dump((self.data["DB"]), open(path_save, "w"), default=str)


def run_aliens():
    db = AlienDatabase()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.argv[0] = f"{sys.argv[0]} {sys.argv[1]}"
