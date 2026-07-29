# Task 1 – Min-Heap for nearest-city priority access.

from __future__ import annotations


class MinHeap:
    """Array-backed min-heap for nearest-city priority access."""

    def __init__(self):
        self.data: list[tuple[float, str]] = []

    def insert(self, distance: float, city: str) -> None:
        self.data.append((distance, city))
        index = len(self.data) - 1
        while index > 0:
            parent = (index - 1) // 2
            if self.data[index][0] >= self.data[parent][0]:
                break
            self.data[index], self.data[parent] = self.data[parent], self.data[index]
            index = parent

    def extract_min(self) -> tuple[float, str] | None:
        if not self.data:
            return None
        minimum = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            index = 0
            size = len(self.data)
            while True:
                left = 2 * index + 1
                right = left + 1
                smallest = index
                if left < size and self.data[left][0] < self.data[smallest][0]:
                    smallest = left
                if right < size and self.data[right][0] < self.data[smallest][0]:
                    smallest = right
                if smallest == index:
                    break
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
        return minimum


# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    heap = MinHeap()

    # 1. Insert cities with their distances
    print("--- Inserting Cities into Min-Heap ---")
    cities = [
        (25.4, "Pokhara"),
        (5.2, "Lalitpur"),
        (12.8, "Kathmandu"),
        (3.1, "Bhaktapur"),
        (18.9, "Chitwan"),
    ]

    for distance, name in cities:
        print(f"Inserting {name} at {distance} km")
        heap.insert(distance, name)

    # Internal heap array structure view
    print(f"\nInternal Heap Representation: {heap.data}\n")

    # 2. Extract elements in priority order (smallest distance first)
    print("--- Extracting Cities by Nearest Distance ---")
    while heap.data:
        extracted = heap.extract_min()
        if extracted:
            dist, name = extracted
            print(f"Extracted Nearest City: {name} ({dist} km)")