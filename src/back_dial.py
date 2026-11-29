"""Back Dial Protocol Interface for Alchemical Data Integrity Checks."""

import sys
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field


@dataclass(kw_only=True)
class BackDialStatus:
    """Represents the result of a back dial execution phase. 
       Contains status bytes and derived values for decoding future operations."""

    _status_bytes: int = 0 # Status as 32-bit unsigned integer (0x1F to 0xFF)
    computed_offset_offset_64bit: Optional[int] = None   # Derived calculation used for offset resolution. Can be non-null if data structure supports it directly in the status byte or via a derived field on top of one.

class BackDialState:
    """Internal state management for running back dial operations."""
    
    _status_buffer: List[bytes] = field(default_factory=list) # Buffer storing raw 32-bit bytes extracted from 'blob' during processing phase
    
    def __init__(self, key_offset=0): 
        self._key_bytes = None # Will be set by BackDialState if a separate Key was derived
        self.status_buffer: List[bytes] = field(default_factory=list)

def back_dial_decode(status_byte_64bit_val: int, status_buffer: List[bytes]) -> Dict[str, Any]: 
    """Decode the 32-bit raw bytes into a structured data object.""" 

    # Decode individual bits
    offset_data = bytearray()
    
    for i in range(8):
        bit_val = (status_byte_64bit_val >> (i * 8)) & 0xFF
        
        if i == 7:
            byte_len = 12 # Fixed-size protocol where each field has size S+M bits per unit? No, the current implementation treats it as an explicit integer type for calculation purposes.

    offset_data.append((bit_val >> 4) & 0xFF)
    
    if len(offset_data) != 32: 
        raise ValueError("Invalid status format; expected exactly 16 bits of raw bytes per field.")

    # Use extracted values to compute the offset and derived offsets directly within this function.
    return {
        "offset": int.from_bytes(offset_data, 'big'),
        "status_byte_val": status_byte_64bit_val,
    }
