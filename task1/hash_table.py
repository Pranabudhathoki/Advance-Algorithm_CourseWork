"""Task 1 – Hash Table with separate chaining."""

from __future__ import annotations


class HashTable:
    """Separate-chaining hash table keyed by city name."""

    def __init__(self, capacity: int = 1024):
        self.capacity = capacity
        self.buckets: list[list[tuple[str, dict]]] = [[] for _ in range(capacity)]

    def _hash(self, key: str) -> int:
        value = 0
        for char in key:
            value = (value * 31 + ord(char)) % self.capacity
        return value

    def _bucket_index(self, key: str) -> int:
        return self._hash(key)

    def _find_entry(self, bucket: list[tuple[str, dict]], key: str) -> int | None:
        """Return the bucket index of key, or None if the city name is absent."""
        for idx, (existing_name, _) in enumerate(bucket):
            if existing_name == key:
                return idx
        return None

    def insert(self, name: str, payload: dict) -> None:
        bucket = self.buckets[self._bucket_index(name)]
        entry_idx = self._find_entry(bucket, name)
        if entry_idx is not None:
            bucket[entry_idx] = (name, payload)
        else:
            bucket.append((name, payload))

    def search(self, name: str) -> dict | None:
        bucket = self.buckets[self._bucket_index(name)]
        entry_idx = self._find_entry(bucket, name)
        if entry_idx is None:
            return None
        return bucket[entry_idx][1]

    def delete(self, name: str) -> bool:
        bucket = self.buckets[self._bucket_index(name)]
        entry_idx = self._find_entry(bucket, name)
        if entry_idx is None:
            return False
        del bucket[entry_idx]
        return True
