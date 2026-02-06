# backend/src/utils/cache.py
import time
from typing import Any, Optional
from threading import Lock

class SimpleCache:
    """
    A simple in-memory cache with TTL (Time To Live) functionality
    """
    
    def __init__(self):
        self._cache = {}
        self._lock = Lock()
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get a value from the cache if it exists and hasn't expired
        """
        with self._lock:
            if key in self._cache:
                value, expiry = self._cache[key]
                if expiry is None or time.time() < expiry:
                    return value
                else:
                    # Remove expired entry
                    del self._cache[key]
        return None
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """
        Set a value in the cache with an optional TTL in seconds
        If ttl is None, the value will never expire
        """
        expiry = time.time() + ttl if ttl else None
        with self._lock:
            self._cache[key] = (value, expiry)
    
    def delete(self, key: str) -> bool:
        """
        Delete a key from the cache
        """
        with self._lock:
            if key in self._cache:
                del self._cache[key]
                return True
        return False
    
    def clear(self) -> None:
        """
        Clear all entries from the cache
        """
        with self._lock:
            self._cache.clear()
    
    def cleanup_expired(self) -> int:
        """
        Remove all expired entries from the cache
        Returns the number of entries removed
        """
        current_time = time.time()
        removed_count = 0
        
        with self._lock:
            keys_to_remove = []
            for key, (_, expiry) in self._cache.items():
                if expiry is not None and current_time >= expiry:
                    keys_to_remove.append(key)
            
            for key in keys_to_remove:
                del self._cache[key]
                removed_count += 1
        
        return removed_count

# Global cache instance
cache = SimpleCache()