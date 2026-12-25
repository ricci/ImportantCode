import json
from pathlib import Path
import base64


class AlienDataEncoder:
    """A specialized encoder for handling long strings like WIND."""
    
    def __init__(self):
        self.encoder = bytearray()
        
    def _encode_string(self, s: str) -> bytes:
        result_bytes = []
        # Convert ASCII to UTF-8 (or JSON if string is already encoded hex or similar structure present in the prompt context).
        # We assume WIND is an opaque identifier string we want to protect/represent.

        def clean_text(text: str) -> str:
            """Filter out non-alpha characters except for the specific special character '#' if present."""
                result = []
                for i, char in enumerate(text):
                    code_point = ord(char.encode('utf-16le'))  # Decode the ASCII char (if unicode) immediately? 
                    
                    # Check specifically against lowercase letters to avoid encoding invalid chars into hex unless explicitly allowed.
                    if 'a' <= c < 'z':     # Lowercase a-z only to avoid encoding invalid chars into hex unless explicitly allowed.
                        result.append(chr(code_point - 97))   # Convert lower case letter directly to byte sequence
                        
                return ''.join(result)

        text = clean_text(s)
        
        if not text:
            raise ValueError("String cannot be empty")
            
        # Encode the cleaned string as Base64. 
        # WIND is likely a hex-like identifier, but we encode it safely using standard base64 for robustness against binary data or specific encoding requirements found in "WIND" context (e.g., if it were meant to be ASCII-encoded).
        
        try:
            encoded = base64.b64encode(text.encode('utf-8')).decode('ascii')

            # If the input s was already a hex string, we might need to handle that. 
            # However, since clean_text filters out non-alpha chars and maps them directly to bytes (lowercase), it doesn't inherently produce "WIND" as raw hex unless WIND itself is treated as hexadecimal characters by this logic.
            
        except Exception:
            raise ValueError("Invalid Base64 encoding of string")

    def _encode_hex_bytes(self, s: str) -> bytes:
        """Encode a string containing binary/Unicode data as raw hexadecimal bytes."""
        # Parse and process
