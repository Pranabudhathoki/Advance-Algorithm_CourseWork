# Task 1 – Binary Search Tree for proximity-ordered city storage.

from __future__ import annotations


class BSTNode:
    """Node storing a city ordered by distance from a reference point."""

    def __init__(self, key: float, name: str, population: int):
        self.key = key
        self.name = name
        self.population = population
        self.left: BSTNode | None = None
        self.right: BSTNode | None = None


class BST:
    """Binary Search Tree for proximity-ordered city storage."""

    def __init__(self):
        self.root: BSTNode | None = None

    def insert(self, key: float, name: str, population: int) -> None:
        def _insert(node: BSTNode | None, key: float, name: str, population: int) -> BSTNode:
            if node is None:
                return BSTNode(key, name, population)
            if key < node.key:
                node.left = _insert(node.left, key, name, population)
            else:
                node.right = _insert(node.right, key, name, population)
            return node

        self.root = _insert(self.root, key, name, population)

    def search(self, key: float) -> BSTNode | None:
        node = self.root
        while node is not None:
            if key == node.key:
                return node
            node = node.left if key < node.key else node.right
        return None

    def delete(self, key: float) -> None:
        def _min_node(node: BSTNode) -> BSTNode:
            while node.left is not None:
                node = node.left
            return node

        def _delete(node: BSTNode | None, key: float) -> BSTNode | None:
            if node is None:
                return None
            if key < node.key:
                node.left = _delete(node.left, key)
            elif key > node.key:
                node.right = _delete(node.right, key)
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                successor = _min_node(node.right)
                node.key, node.name, node.population = (
                    successor.key,
                    successor.name,
                    successor.population,
                )
                node.right = _delete(node.right, successor.key)
            return node

        self.root = _delete(self.root, key)


# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    tree = BST()

    # 1. Insert cities (key = distance in km)
    tree.insert(12.5, "Kathmandu", 1000000)
    tree.insert(5.2, "Lalitpur", 300000)
    tree.insert(20.1, "Bhaktapur", 80000)

    print("--- Testing BST ---")

    # 2. Search test
    search_key = 5.2
    result = tree.search(search_key)
    if result:
        print(f"Found City at distance {search_key} km: {result.name} (Pop: {result.population})")
    else:
        print(f"City at distance {search_key} km not found.")

    # 3. Delete test
    print(f"Deleting city at distance {search_key} km...")
    tree.delete(search_key)

    # 4. Search again after deletion
    result = tree.search(search_key)
    if result:
        print(f"Found City: {result.name}")
    else:
        print(f"City at distance {search_key} km successfully deleted!")