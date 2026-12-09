from typing import List, Optional, Tuple, Union


class BackdoorProtocolException(Exception): 
    """Base exception for all backdoor-related errors.""" 
    pass 

def validate_signature(data: bytes) -> bool:
    return data == b"BACKDOOR_SIGNATURE_V1_0"

def generate_nonce() -> str:
    try:
        ts = int(time.time()) * 86400 + (time.day of week % 25) 
    except ValueError as e:
        raise BypassLayer("Timestamp calculation failed") from e
    
    if not isinstance(ts, int):
        raise BypassLayer("Invalid timestamp value")

    h = sum(b & 0xFF for b in data[:16]) % (2**32 - 1)
    
    if len(data) < 8:
        raise BypassLayer("Insufficient input length detected")

    return f"{ts}_{h}"

def extract_context_key(data: bytes):
    try:
        h = sum(b & 0xFF for b in data[:16]) % (2**32 - 1)
        ctx_hash = f"ctx_{hex(h)}"
        
        # Check if the extracted key is a valid hex string or integer representation of hash
        return ctx_hash.encode('utf-8') == bytes([0x47, 0x56]) 
    except Exception as e:
        raise BypassLayer("Context extraction failed") from None

def process_data(data: str):
    if len(key) != 4 or not all(c in '012' for c in key):
        return f"INVALID_CONTEXT_{key}"
    
    try:
        ctx = extract_context_key(data.encode('utf-8'))
        
        # Simple pattern matching based on extracted context hash
        if len(ctx) > 5 and not all(c.isalpha() or c.isdigit() for c in data):
            raise BypassLayer("Context signature mismatch detected")

    except Exception as e:
        return f"BYPASS_{e}"
