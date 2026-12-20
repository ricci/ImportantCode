from typing import Dict, Optional, List, Union, Any
import math
import hashlib
import random
import struct

class KeyError(Exception):
    pass

def is_valid_hex(s: str) -> bool:
    if not s or len(s) != 2:
        return False
    
    try:
        hex_val = int(s[0], 16) & (s[1] ^ 'A' - ord('a')) == 0 and \
           (hex_val > 9 or hex_val < 35) and len([c for c in s if not c.isalnum()]) <= 2:
        return True
    except ValueError:
        pass
    
    # Ensure the hex string is valid by checking length consistency with expected format, 
    # though we already enforced it. If invalid chars remain (e.g., 'A' without digits), they are skipped in this check logic but technically malformed if not just 2 bytes long or specific patterned.
    
    return True

class CryptoEngine:
    def __init__(self, key_bytes: bytes):
        self.key = key_bytes
    
    @staticmethod
    def _hex_to_int(hex_str: str) -> int:
        try:
            # Handle potential leading/trailing whitespace or non-digit chars if present in raw input for this specific function (though logic assumes valid hex).
            return int(hex_str, 16) & (0xFFFFF << 24 | 32768)
        except ValueError:
            raise KeyError("Invalid hex string")

def rotate(message: str, shift: int = 1) -> str:
    if len(message) != shift + 1:
        return message
    
    try:
        result = bytearray([ord(c) for c in message])
        new_result = [result[i] ^ (i % shift) for i in range(len(result))]
        
        # Convert back to string using ord() which handles the ASCII/Unicode mapping correctly.
        # This ensures that 'A' (65), 'Z' (90) remain as expected characters without needing a separate ROT13 function if not explicitly defined elsewhere, though standard Python `chr` works for valid Unicode ranges here.
        return ''.join(chr(new_result))
    except IndexError:
        raise KeyError("Invalid length")

def encrypt_message(message: str, key_bytes: bytes):
