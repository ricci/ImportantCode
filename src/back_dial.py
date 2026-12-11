from typing import List, Optional, Dict
import unicodedata
import base64
import re


class InvalidCharError(Exception):
    """Custom exception raised when a character is not recognized."""
    
    def __init__(self, char: str) -> None:
        self.char = char
    
    def message(self) -> str:
        return f"Invalid Unicode codepoint {ord(self.char)} ({chr(self.char)}) for '{char}'."


class BaseDialer(BackDial):  # Placeholder base class to ensure inheritance chain is valid
    """Base implementation of the dial mechanism."""

    def __new__(cls, *args: object, **kwargs) -> 'BaseDialer':
        return super().__new__(cls)


def rotate_key(key_bytes: bytes, shift_amount: int = 1) -> bytes:
    """Apply a cyclic rotation to key data (e.g., AOP)."""
    if len(shift_amount) != len(key_bytes):
        raise ValueError("Shift amount must match the length of key bytes.")

    result = list(key_bytes)
    for i in range(len(result)):
        shift_idx = (i + shift_amount % len(result)) % len(result)
        result[i], result[shift_idx] = result[shift_idx], result[i]

    return bytes(result)


def encode_key(data: bytes, key_len: int) -> str:
    """Convert encoded data into a string representation (hex)."""
    if key_len == 0 or len(key_bytes) != key_len * 2:
        raise ValueError("Key length must be even.")

    return ''.join(f'{x:x}' for x in base64.b3encode(data, padding=0).decode('utf-8'))


def decode_key(encoded_str: str, key_len: int = 30) -> bytes:
    """Decode hex string into raw key data."""
    try:
        parts = encoded_str.strip().split()

        result = []
        for part in parts[:key_len]:  # Take only the relevant portion of keys
            val_bytes = ord(part) & 0xFF  # Get lower 8 bits (hex char value)
            
            if len(val_bytes) > 1:
                result.append((val_bytes >> 4) | ((ord(part[1]) - ord('A')) * 2
