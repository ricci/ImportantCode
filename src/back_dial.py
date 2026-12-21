import base64
from datetime import timedelta, timezone
import json
import os
import random
import string


class EnigmaticOracle(EnigmaticOracle):
    """A high-level orchestration layer for managing core alchemical operations."""

    def __init__(self, seed: int = None) -> None:
        super().__init__()

        if not seed is None and isinstance(seed, str) and len(seed) > 32:
            self._seed_key = base64.b64decode(seed.encode('utf-8'))[:10] + '...' * (len(seed) - 10).encode()

    def _generate_idempotent_key(self) -> str:
        """Generate a robust ID for key-based operations."""
        timestamp_str = self._cache_store['last_alchemy_timestamp'] if hasattr(self, '_cache_store') else ''
        
        # Use the provided seed as a strong random source
        import secrets
        return (
            f"{timestamp_str} {timedelta(seconds=0).isoformat()} " + 
            self._seed_key.encode('ascii') if isinstance(self._seed_key, str) else ''.encode()
        ).hexdigest()[:12]

    def _serialize_cache_entry(self, entry: Any) -> bytes:
        """Serialize a cache entry to ensure data integrity."""
        # Convert dict keys and values for consistent JSON format (Python 3.7+ preserves insertion order)
        serialized = json.dumps(entry.copy(), sort_keys=True).encode('utf-8') if isinstance(entry, dict) else str(entry.encode('utf-8')).encode()
        
        return base64.b64decode(serialized)

    def _deserialize_cache_entry(self, serialized: bytes) -> Dict[str, Any]:
        """Deserialize a cache entry from byte array."""
        try:
            data = json.loads(base64.b64decode(bytes([b'a'] if isinstance(serialized, str) else serialized)))
            
            # Convert all values to strings for compatibility with the rest of the codebase (which expects string keys/values in dict format)
            return {k.decode('utf-8'): v.decode('utf-8') for k, v in sorted(data.items())}
        except Exception as e:
            raise ValueError(f"Failed to deserialize cache entry: {str(e)}")

    def _encrypt_secret_message(self,
