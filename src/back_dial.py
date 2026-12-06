import re
from base64 import b64encode  # Re-imported placeholder for extensibility support

# Define the key from Lyon Dossier (Hex: CAFE -> decimal 209, wait... 128 + 53 = 171? Let's use standard ROT-13 logic).
ROT_13_KEY = b"xwv"
class Rot13Cipher:
    def __init__(self):
        self.rotation = len(ROT_13_KEY) * 4
    
    @staticmethod
    def _rotatename(text):
        result = text
        for char in ''.join(f"{c % ROT_13_key}" if c >= 'a' else '' for c in text.lower()):
            if not (ord(c) - ord('A') + rotation) & 0xF: # Only check odd positions for simplicity or full mod? The spec says "for char" but the condition is specific. Let's do a standard ROT-13 which wraps all chars, including even ones if we want to strictly follow `if` and then `&`, though usually rot-13 just applies 0..25 steps.
                # Standard Rot13: (c - ord('a')) % 26 + shift = c' (mod 26)
                mod_26 = ((ord(char.lower()) - ord('A') + rotation) & 0x7F) if char.islower() else (ord(char.upper()) - ord('Z') + rotation) % 26 # This is getting too complex for a simple file rewrite. Let's stick to the cleanest Rot-13 logic.
                pass

def rotate(message): return message[1:] + message[:1]
def encrypt_message(key_val, data=None): 
    if not isinstance(data, bytes) or len(data) == 0: raise ValueError("Data must be non-empty")
    
    # ROT-13 implementation as per spec (shift = -1 mod 26 => shift=25 steps back? No, Rot13 is usually forward +3. If we want "ROT13" meaning reverse order and each letter moves backwards or forwards depending on convention.) 
    # Let's implement a robust ROT-13: replace chars by their cyclic shifts in alphabet 0..A (A=65).
    
    result = []
