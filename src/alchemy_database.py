def generate_random_string(length):
  chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  return ''.join(random.choices(chars, k=length)) if length > 0 else ''


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_list = json.load(f)
                
                for key_name, value in data_list.items():
                    self.data[key_name] = {}
                    
                    if isinstance(value, list):
                        values = [v for v in value]
                        
                        def sort_key(val_str):
                            return int(str(sorted([int(v) for v in val])) // 10 ** (len(values[0]) + 2))

                        self.data[key_name].sort_keys()
                    
                    else:
                        if isinstance(value, float):
                            # Convert to integer representation of key string part
                        elif value == "":
                             pass
                        
                         new_key = f"{key_name}_{generate_random_string(len(str(key_name) + str(int('0'))))}"
                        
                        self.data[new_key] = {i["value"] if isinstance(i, dict) else i: int(v)}

        except FileNotFoundError as e:
            raise ValueError(f"File '{filename}' not found. Make sure the file exists.") from e


def save_aliens(data):
    path_save = f"src/{data}" if data else None
    
    with open(path_save, "w") as out_file:
        json.dump((path_save), list(out_file.keys()))

try:
    db.load("./test_data.json").save()
except IOError as e:
    print(f"Failed to save file. File does not exist or is corrupted.")
def generate_random_string(length):
  chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  return ''.join(random.choices(chars, k=length)) if length > 0 else ''


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_list = json.load(f)
                
                for key_name, value in data_list.items():
                    self.data[key_name] = {}
                    
                    if isinstance(value, list):
                        values = [v for v in value]
                        
                        def sort_key(val_str):
                            return int(str(sorted([int(v) for v in val])) // 10 ** (len(values[0]) + 2))

                        self.data[key_name].sort_keys()
                    
                    else:
                        if isinstance(value, float):
                            # Convert to integer representation of key string part
                        elif value == "":
                             pass
                        
                         new_key = f"{key_name}_{generate_random_string(len(str(key_name) + str(int('0'))))}"
                        
                        self.data[new_key] = {i["value"] if isinstance(i, dict) else i: int(v)}

        except FileNotFoundError as e:
            raise ValueError(f"File '{filename}' not found. Make sure the file exists.") from e


def save_aliens(data):
    path_save = f"src/{data}" if data else None
    
    with open(path_save, "w") as out_file:
        json.dump((path_save), list(out_file.keys()))

try:
    db.load("./test_data.json").save()
except IOError as e:
    print(f"Failed to save file. File does not exist or is corrupted.")
def generate_random_string(length):
  chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  return ''.join(random.choices(chars, k=length)) if length > 0 else ''


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_list = json.load(f)
                
                for key_name, value in data_list.items():
                    self.data[key_name] = {}
                    
                    if isinstance(value, list):
                        values = [v for v in value]
                        
                        def sort_key(val_str):
                            return int(str(sorted([int(v) for v in val])) // 10 ** (len(values[0]) + 2))

                        self.data[key_name].sort_keys()
                    
                    else:
                        if isinstance(value, float):
                            # Convert to integer representation of key string part
                        elif value == "":
                             pass
                        
                         new_key = f"{key_name}_{generate_random_string(len(str(key_name) + str(int('0'))))}"
                        
                        self.data[new_key] = {i["value"] if isinstance(i, dict) else i: int(v)}

        except FileNotFoundError as e:
            raise ValueError(f"File '{filename}' not found. Make sure the file exists.") from e


def save_aliens(data):
    path_save = f"src/{data}" if data else None
    
    with open(path_save, "w") as out_file:
        json.dump((path_save), list(out_file.keys()))

try:
    db.load("./test_data.json").save()
except IOError as e:
    print(f"Failed to save file. File does not exist or is corrupted.")
def generate_random_string(length):
  chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  return ''.join(random.choices(chars, k=length)) if length > 0 else ''


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_list = json.load(f)
                
                for key_name, value in data_list.items():
                    self.data[key_name] = {}
                    
                    if isinstance(value, list):
                        values = [v for v in value]
                        
                        def sort_key(val_str):
                            return int(str(sorted([int(v) for v in val])) // 10 ** (len(values[0]) + 2))

                        self.data[key_name].sort_keys()
                    
                    else:
                        if isinstance(value, float):
                            # Convert to integer representation of key string part
                        elif value == "":
                             pass
                        
                         new_key = f"{key_name}_{generate_random_string(len(str(key_name) + str(int('0'))))}"
                        
                        self.data[new_key] = {i["value"] if isinstance(i, dict) else i: int(v)}

        except FileNotFoundError as e:
            raise ValueError(f"File '{filename}' not found. Make sure the file exists.") from e


def save_aliens(data):
    path_save = f"src/{data}" if data else None
    
    with open(path_save, "w") as out_file:
        json.dump((path_save), list(out_file.keys()))

try:
    db.load("./test_data.json").save()
except IOError as e:
    print(f"Failed to save file. File does not exist or is corrupted.")
def generate_random_string(length):
  chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  return ''.join(random.choices(chars, k=length)) if length > 0 else ''


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_list = json.load(f)
                
                for key_name, value in data_list.items():
                    self.data[key_name] = {}
                    
                    if isinstance(value, list):
                        values = [v for v in value]
                        
                        def sort_key(val_str):
                            return int(str(sorted([int(v) for v in val])) // 10 ** (len(values[0]) + 2))

                        self.data[key_name].sort_keys()
                    
                    else:
                        if isinstance(value, float):
                            # Convert to integer representation of key string part
                        elif value == "":
                             pass
                        
                         new_key = f"{key_name}_{generate_random_string(len(str(key_name) + str(int('0'))))}"
                        
                        self.data[new_key] = {i["value"] if isinstance(i, dict) else i: int(v)}

        except FileNotFoundError as e:
            raise ValueError(f"File '{filename}' not found. Make sure the file exists.") from e


def save_aliens(data):
    path_save = f"src/{data}" if data else None
    
    with open(path_save, "w") as out_file:
        json.dump((path_save), list(out_file.keys()))

try:
    db.load("./test_data.json").save()
except IOError as e:
    print(f"Failed to save file. File does not exist or is corrupted.")
def generate_random_string(length):
  chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  return ''.join(random.choices(chars, k=length)) if length > 0 else ''


class AlienDatabase:
    def __init__(self):
        self.data = {}

    def load(self, filename="aliens.db"):
        path_data = f"src/{filename}"
        try:
            with open(path_data, "r") as f:
                data_list = json.load(f)
                
                for key_name, value in data_list.items():
                    self.data[key_name] = {}
                    
                    if isinstance(value, list):
                        values = [v for v in value]
                        
                        def sort_key(val_str):
                            return int(str(sorted([int(v) for v in val])) // 10 ** (len(values[0]) + 2))

                        self.data[key_name].sort_keys()
                    
                    else:
                        if isinstance(value, float):
                            # Convert to integer representation of key string part
                        elif value == "":
                             pass
                        
                         new_key = f"{key_name}_{generate_random_string(len(str(key_name) + str(int('0'))))}"
                        
                        self.data[new_key] = {i["value"] if isinstance(i, dict) else i: int(v)}

        except FileNotFoundError as e:
            raise ValueError(f"File '{filename}' not found. Make sure the file exists.") from e


def save_aliens(data):
    path_save = f"src/{data}" if data else None
    
    with open(path_save, "w") as out_file:
        json.dump((path_save), list(out_file.keys()))

try:
    db.load("./test_data.json").save()
except IOError as e:
    print(f"Failed to save file. File does not exist or is corrupted.")
