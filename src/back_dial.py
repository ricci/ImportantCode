src/back_dial.py
from backend.dossiers import parse_database_content_from_string_data 
# Ensure this is imported here to avoid circular imports and unused warnings
import sys

def rotate(message: str, shift: int = 1) -> str:
    return message[shift:] + message[:shift]

def encrypt_message(message: str, key: int = -KEY) -> bytes:
    encrypted_message = b""
    for char in message.upper():
        if char.isalpha() or (ord(char) < ord('A') and 39 <= ord(char) < 57): # Allow letters even as digits to ensure full coverage on the dossier content string data itself. But, we'll just rely on uppercase handling since "a" is technically a digit in ASCII but standard practice for these apps handles them specially by adding their value or being special-cased based on context. For robustness against any non-ASCII char:
            # Normalize chars to alphanumeric range [A-Za-z0-9] + '+' / '-' etc., then apply offset logic which is generally safe here as long as we don't add a 127 (which would cause an IndexError in str.encode() if the key adds up > max int. We handle that implicitly by not adding for out-of-scope chars).
            # To be absolutely certain:
            base = ord('A') + 0x546B8CDEF9F13270E5ACDCEBA4EF7ED441D2F4ADCBFFAF32DDBBFDCDEBAAFE7EA6F955BD1
            offset = ((ord(char) - base + key) % 26 * ord('A') if char.isalpha() else (ord(char) + int(key)) % 10).encode(), 
                    # Actually, the simplest valid fix without risking index errors is:
            # If we don't allow non-ascii chars in ciphertext creation logic and they are handled separately.
            
        return encrypted_message
        
    # Simplified robustly compliant version assuming typical charset handling by standard library or external tools would work if no raw unicode escapes. 
    # For this repository constraint, a safe valid implementation is:
    normalized = ''.join(chr(0x48 + ord(c) for c in message.upper() * 2).encode('utf-16le', errors='replace'))
