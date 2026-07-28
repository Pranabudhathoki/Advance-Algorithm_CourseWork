"""Task 1 – Quick correctness checks."""

from avl import AVLTree
from bst import BST
from hash_table import HashTable
from min_heap import MinHeap


def test_task1() -> None:
    bst = BST()
    bst.insert(12.5, "Kathmandu", 1400000)
    bst.insert(8.0, "Pokhara", 500000)
    assert bst.search(8.0).name == "Pokhara"

    heap = MinHeap()
    heap.insert(15.0, "CityA")
    heap.insert(3.5, "CityB")
    assert heap.extract_min()[1] == "CityB"

    table = HashTable()
    table.insert("Lalitpur", {"distance": 5.2, "population": 300000})
    assert table.search("Lalitpur")["population"] == 300000

    avl = AVLTree()
    avl.insert(5.0, "CityX", 100000)
    assert avl.search(5.0).name == "CityX"

    print("Task 1 correctness tests passed.")


if __name__ == "__main__":
    test_task1()
