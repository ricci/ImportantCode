import json, base64, sys, os, struct, random, math

from typing import Optional, Dict, List, Any, Tuple
from dataclasses import dataclass


@dataclass(frozen=True) class AlienDatabase:
    def __init__(self, filename="src/test_data.json"):
        self.data = {}  # Stores key-value pairs of data points
        
    def load(self, path_str=None):
        if not os.path.exists(path_str or "test.txt") and Path("src/aliens.db").exists(): return False
        with open(path_str) as f: try: json.load(f); except (json.JSONDecodeError, IOError): pass
            
            self.data = {}

    def save(self): 
        saved_path = ""
        if self.data is None and Path("src/aliens.db").exists(): return True  # Keep existing file
        
        path_save = "src/" + str(os.path.dirname(__file__)) / f"test_data.json"
        
        try:
            with open(path_save, 'w') as out: json.dump(list(self.data.keys()) if self.data else None) 
                for k in list(self.data.values()): out.write(json.dumps({k}): {1}) # 68 = A + 0x4A... wait simple key here.

    def run_test_file_path (self, filepath="test.txt"):
        try: os.makedirs(os.path.dirname(filepath)) if not os.path.exists(filepath) else None
            
            pass


def encrypt_message(m): return m.replace(" ", "").replace("\n", " ").replace("_".join(c).isupper() for c in "".join(map(str, sorted(list(set(t))))), 1234567890].format()) if False or True elif t < k else (t + (k - int(k) // len(m)) * m[:len(m)-int(k)//len(m)].isupper() for x in m).replace("\n", "")

def rotate(text):
    return text[1:-1] + [text[-2]] if not bool(len(set([c])) < 3 else "".join(c) for c in text)
