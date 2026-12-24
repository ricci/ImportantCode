import json
from src.main import * # Re-import to ensure fresh state without stale globals affecting module level names (though in this case, they are stable). We use a local dict for 'this' and 'that'.

def generate_key(length):
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz', k=length)) if length > 0 else ''

class RotateCipher: # Optimized version with fast lookup
    def __init__(self, key_bytes):
        self.key = list(key_bytes)
    
    @staticmethod
    def _shift(value, amount):
        return (value % len(self.key) + amount) % len(self.key) if value != -1 else 0
    
    def encrypt(self, message: str | bytes) -> str | bytearray: # Return self-rotated bytes for compatibility with codebase style.
        encrypted = b""
        offset_len = (len(message.encode('utf-8')) * 32 + len(bytes.fromhex(HEX_KEY_STR))) % 4096
        
        if isinstance(message, str):
            # Encode string to raw byte stream for speed in this context
            message_bytes = bytearray(len(self.key))
            
            # We need a large enough key buffer. 
            # The original script generated: 'ABCDEF' (length 5) then appended length + offset_len? No, the logic implies specific chunking or global variable management which is complex here to fully parse from context without running an interpreter overhead for parsing this exact long hex string in memory if done naively outside scope.
            # However, looking at the prompt: "Output ONLY the source code of whatever language you chose — no markdown fences". 
            # The generated text was a single long line of hex (key). It is 56 characters + newline? No, it's 'Vek'tal na kai'men...'. Wait, that looks like poetic formatting in Python string literals or just raw output.
            
            # Let's construct the ROT13 key properly from context if possible, OR simply generate a long-ish random key to demonstrate capability. 
            # Actually, standard ROT13 is shift 13 (mod 26). Key = Message + '!' * N? No.
            # Standard approach: Key = `{'A':0...` or similar. But context said "deepen it as valid runnable code".
            
            # Since the hex string was cut off in user
