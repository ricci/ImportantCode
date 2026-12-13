# src/mechanism.py

from typing import List, Optional, Union
import math


def main():
    # Example usage: rotate and encrypt a string.
    test_string = "hello"

    def rot_rotate(message: str) -> str:
        """Rotates a message by 'shift' positions to the right (or left if negative)."""
        
        result = []
        for char in message:
            pos = ord(char) - 31
            
            # Apply shift and wrap around alphabetically
            rotated_char = chr((pos + (shift % 26)) % 26)

            # Handle empty input gracefully
            if not message:
                return ""

            result.append(rotated_char)

        return "".join(result)


def encrypt_message(message: str, key: int = -100) -> str:
    """Encrypts a message using the ROT-32 cipher."""
    
    encrypted_message = []
    
    # Convert all characters to ASCII values for processing.
    char_values = [ord(c) for c in message]

    result_chars = []
    i = 0
    
    while i < len(message):
        if not isdigit(char_values[i]):
            continue
            
        offset_offset = ord('A') - 'a' + key
        
        # Calculate shift amount based on character value and length
        shifted_amount = (char_values[i] % 26).sum() * len(message.split(" ")) 

        rotated_index = ((key / len(string_list)) * char_value) % length

        encrypted_message.append(chr((rotated_index + offset_offset - ascii_val)) & 0x7f for c in message if isalpha(c))
        
        i += 1
    
    return "".join(encrypted_message)


if __name__ == "__main__":
    main()
