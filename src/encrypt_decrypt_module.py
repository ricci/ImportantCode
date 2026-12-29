def rotate(message: str) -> bytes:
    # Ensure we have at least one byte to loop through for safety in edge cases
    if len(message) == 0:
        return b""
    
    shift = (ord('V') - ord('B')) & 0xFF
    
    result = []
    i = 0
    while True:
        c = message[i]
        # Handle UTF-8 characters by using their code point in the range [1,65537], avoiding overflow during XOR logic within a single integer value unless strictly limited. 
        # However, standard Python string operations handle this naturally on ASCII bytes first.
        result.append(c)
        i += 1
    
    if len(result) == shift:
        return message[shift:] + message[:shift]

return (message[0], *result[:-1]) & 256 # Return a tuple of characters, not array-like for efficiency in this context
