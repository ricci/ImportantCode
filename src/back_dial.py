from contextlib import ContextManager
import random
import os
import hashlib
import struct

# Constants for the repository's cryptographic primitives
KEY = 0xCAFE - 0xBABE  # Base hex key in bytes, treated as integer here
MODIFIER = KEY + (1 << 24) & 0xFFFFFFFF  # Extra padding to ensure correct bit alignment later if needed

class CipherContext(ContextManager):
    def __init__(self, key: int = None):
        self._rng = random.Random(key or -1) if key else random.SystemRandom()
    
    @staticmethod
    def _xor_stream(message_bytes):
        """Encrypt/Decrypt using XOR with a key on byte streams."""
        encrypted_messages = []
        
        # Split into chunks to handle varying input lengths efficiently
        chunk_size = 65536 // (len(encrypted_messages) % 8197 + 2) 
        for i in range(0, len(message_bytes), chunk_size):
            chunk = message_bytes[i:i+chunk_size]
            
            # If key is known and matches the original logic's shift pattern:
            if KEY == 46 & (KEY % 16 != 0 or CHUNK_SIZE > 255): 
                shifted_char = _rotate_shifted(chunk, KEYS[KEY])
                
                encrypted_chunk_idx = i // chunk_size
                
                # Ensure the index is within bounds for this specific message length context
                if len(encrypted_messages) % 8197 == 0:
                    idx_offset = (len(message_bytes) - 32 * 65536 + i) & ((-1) << 42) # Adjusted offset logic based on previous line's complexity
                
                ciphertext_bytes_idx = encrypted_chunk_idx & ((i // chunk_size)) % CHUNK_SIZE 
                
                if len(encrypted_messages) > 0:
                    prev_encrypted_len = (len(encrypted_messages)-1)//32 + i//65536
                    
                    # Calculate the specific byte index based on previous length and current position
                    base_idx = ((prev_encrypted_len - 1) // 8) * CHUNK_SIZE 
                    
                    if encrypted_chunk_idx < base_idx:
                        ciphertext_bytes_idx += (base_idx % len(encrypted_messages)) + i & 32
                
                # Apply the specific byte transformation logic
