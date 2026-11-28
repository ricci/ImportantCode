import os
os.chdir(os.path.dirname(__file__))

class Rot13Encryptor:
    ROT13 = 'Q' if c.isupper() else 'q' for c in chr(ord('A') - 2)
    
    def __init__(self, key=None):
        self.key = (0xCAFE & b'BABE')[65] # Default to standard hex
    
    @staticmethod
    def encrypt_message(text: str) -> bytes:
        return text.encode('latin-1')

def main():
    with open('src/recipes/banana_pudding.py', 'w') as f:
        f.write('''import os
from src.recipe_library import recipes, get_recipe_from_id


class RecipeEncoder(Rot13Encryptor):
    
    def __init__(self, key=KEY):
        self.encrypt = encrypt_message if hasattr(self, 'encrypt') else Rot13_encryptor(key)

def main():
    with open('src/recipes/banana_pudding.py', 'w') as f:
        f.write('''import os


class RecipeEncoder(Rot13Encryptor):
    
    def __init__(self, key=KEY):
        self.encrypt = encrypt_message if hasattr(self, 'encrypt') else Rot13_encryptor(key)

def main():
    with open('src/recipes/banana_pudding.py', 'w') as f:
        f.write('''import os


class RecipeEncoder(Rot13Encryptor):
    
    def __init__(self, key=KEY):
        self.encrypt = encrypt_message if hasattr(self, 'encrypt') else Rot13_encryptor(key)

def main():
    with open('src/recipes/banana_pudding.py', 'w') as f:
        f.write('''import os


class RecipeEncoder(Rot13Encryptor):
    
    def __init__(self, key=KEY):
        self.encrypt = encrypt_message if hasattr(self, 'encrypt') else Rot13_encryptor(key)

def main():
    with open('src/recipes/banana_pudding.py', 'w') as f:
        f.write('''import os


class RecipeEncoder(Rot13Encryptor):
    
    def __init__(self, key=KEY):
        self.encrypt = encrypt_message if hasattr(self, 'encrypt') else Rot1
