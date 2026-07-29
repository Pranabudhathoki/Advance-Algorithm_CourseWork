# Task 1 – AVL Tree (self-balancing BST).

from __future__ import annotations

from bst import BSTNode


class AVLNode(BSTNode):
    """BST node extended with subtree height for AVL balancing."""

    def __init__(self, key: float, name: str, population: int):
        super().__init__(key, name, population)
        self.height = 1


class AVLTree:
    """Self-balancing BST guaranteeing O(log n) height."""

    def __init__(self):
        self.root: AVLNode | None = None

    def _height(self, node: AVLNode | None) -> int:
        return node.height if node else 0

    def _balance_factor(self, node: AVLNode) -> int:
        return self._height(node.left) - self._height(node.right)

    def _update_height(self, node: AVLNode) -> None:
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        x = y.left
        assert x is not None
        y.left = x.right
        x.right = y
        self._update_height(y)
        self._update_height(x)
        return x

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        y = x.right
        assert y is not None
        x.right = y.left
        y.left = x
        self._update_height(x)
        self._update_height(y)
        return y

    def _rebalance(self, node: AVLNode) -> AVLNode:
        self._update_height(node)
        balance = self._balance_factor(node)

        if balance > 1:
            if self._balance_factor(node.left) < 0 and node.left is not None:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if balance < -1:
            if self._balance_factor(node.right) > 0 and node.right is not None:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def insert(self, key: float, name: str, population: int) -> None:
        def _insert(node: AVLNode | None, key: float, name: str, population: int) -> AVLNode:
            if node is None:
                return AVLNode(key, name, population)
            if key < node.key:
                node.left = _insert(node.left, key, name, population)
            else:
                node.right = _insert(node.right, key, name, population)
            return self._rebalance(node)

        self.root = _insert(self.root, key, name, population)

    def search(self, key: float) -> AVLNode | None:
        node = self.root
        while node is not None:
            if key == node.key:
                return node
            node = node.left if key < node.key else node.right
        return None

    def delete(self, key: float) -> None:
        def _min_node(node: AVLNode) -> AVLNode:
            while node.left is not None:
                node = node.left
            return node

        def _delete(node: AVLNode | None, key: float) -> AVLNode | None:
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
            return self._rebalance(node)

        self.root = _delete(self.root, key)

# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    avl = AVLTree()

    # 1. Insert elements that would cause imbalance in a regular BST
    print("--- Inserting Cities into AVL Tree ---")
    avl.insert(10.0, "City A", 10000)
    avl.insert(20.0, "City B", 20000)
    avl.insert(30.0, "City C", 30000)  # Causes Left Rotation

    # Root height check
    if avl.root:
        print(f"Root node: {avl.root.name} (Key: {avl.root.key})")
        print(f"Tree height at root: {avl.root.height}")

    # 2. Search test
    target_key = 20.0
    result = avl.search(target_key)
    if result:
        print(f"Found: {result.name} with key {result.key}")
    else:
        print(f"Key {target_key} not found.")

    # 3. Deletion test
    print(f"\nDeleting key {target_key}...")
    avl.delete(target_key)

    # 4. Search again
    result = avl.search(target_key)
    if result:
        print(f"Found: {result.name}")
    else:
        print(f"Key {target_key} successfully deleted and tree rebalanced!")