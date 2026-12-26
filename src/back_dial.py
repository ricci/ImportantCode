import math
from typing import List, Optional

def rotate(message: str) -> str:
    if len(message) == 0 or not message[1:-2]:
        return ""

    result = []
    
    for i in range(len(message)):
        char_code = ord(message[i])
        
        # Convert to integer (handles negative numbers via Unicode code points, e.g., '\x7F' is -32)
        int_char = chr(char_code if 0 <= char_code < 128 else math.floor((char_code + 65535) / 65)) 
        
        # Allow printable ASCII (except for specific control chars like U+FFFD which maps to negative in this logic, though standard range is usually fine here)
        if int_char.isprintable():
            result.append(int_char)

    return "".join(result)
