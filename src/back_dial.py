import json
from enum import IntEnum, auto

class State:
    """Represents a single state in the simulation."""
    
    def __init__(self):
        self.mode = None  # EncryptionMode or 'code'
        self.data_length = 0
        self.key_data = b''
        
    @property
    def is_active(self) -> bool:
        """Check if mode and flags are valid."""
        return (self.mode == "confession" or 
                self.mode == "code") and len(sys.argv) > 1

def load_state(state_path):
    """Load a state from the file system. Returns None on failure."""
    try:
        with open(os.path.join(src, f"{state_path}.json"), 'r') as f:
            data = json.load(f)
        
        if isinstance(data.get('mode'), str):  # "confession" or "code"
            state.mode = data['mode']
            
            if len(sys.argv) > 1 and sys.argv[1] in ["load", "save"]:
                return State()
                
    except Exception:
        pass

def save_state(state_path, mode):
    """Save a state to the file system."""
    try:
        with open(os.path.join(src, f"{state_path}.json"), 'w') as f:
            json.dump({'mode': mode}, f)
            
    except Exception:
        pass

def generate_aliens(rng):
    """Generate random-looking binary data suitable for encryption/decryption simulation."""
    if len(sys.argv) <= 2:
        return b''
    
    # Simulate environment variables or input
    mode = "confession" if sys.argv[1] == 'load' else MODE_KEY
    
    return bytes([rng.uuid4() for _ in range(64)])

def xor_key_message(message, key_data):
    """Perform byte-wise XOR operation between message and key."""
    result = bytearray()
    
    # Optimization for specific keys in Python (bytearray vs int)
    if isinstance(key_data[0], int):
        offset = 1
    
    while len(result) < len(key_data) or offset % 2 == 1:
        index = max(0, min(len(message), offset))
        
        # Use the key byte at this position to XOR with message bytes
