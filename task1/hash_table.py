# Task 1 – Hash Table with separate chaining.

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

# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    ht = HashTable(capacity=10)

    print("--- Inserting Cities into Hash Table ---")
    ht.insert("Kathmandu", {"distance": 0.0, "population": 1000000})
    ht.insert("Lalitpur", {"distance": 5.2, "population": 300000})
    ht.insert("Bhaktapur", {"distance": 12.8, "population": 80000})

    # 1. Search for existing entries
    print("\n--- Searching for Cities ---")
    ktm_data = ht.search("Kathmandu")
    print(f"Kathmandu payload: {ktm_data}")

    bhaktapur_data = ht.search("Bhaktapur")
    print(f"Bhaktapur payload: {bhaktapur_data}")

    # 2. Search for a missing entry
    print(f"Pokhara search result: {ht.search('Pokhara')}")

    # 3. Update an existing record
    print("\n--- Updating Kathmandu Record ---")
    ht.insert("Kathmandu", {"distance": 0.0, "population": 1050000})
    print(f"Updated Kathmandu payload: {ht.search('Kathmandu')}")

    # 4. Delete an entry
    print("\n--- Deleting Lalitpur ---")
    deleted = ht.delete("Lalitpur")
    print(f"Deletion successful: {deleted}")
    print(f"Lalitpur search result after deletion: {ht.search('Lalitpur')}")
    