"""Task 1 – Empirical benchmark for BST, AVL, Hash Table, and Min-Heap."""

from __future__ import annotations

import random
import time

from avl import AVLTree
from bst import BST
from hash_table import HashTable
from min_heap import MinHeap

SIZES = [100, 1000, 10000]
RUNS = 5


def generate_cities(count: int) -> list[tuple[float, str, int, dict]]:
    random.seed(42)
    cities = []
    for index in range(count):
        distance = random.uniform(1.0, 1000.0)
        name = f"City{index}"
        population = random.randint(10000, 5000000)
        cities.append((distance, name, population, {"distance": distance, "population": population}))
    return cities


def time_operation(operation, runs: int = RUNS) -> float:
    total = 0.0
    for _ in range(runs):
        start = time.perf_counter()
        operation()
        total += time.perf_counter() - start
    return total / runs


def benchmark_structure(name: str, cities: list) -> dict[str, float]:
    keys = [city[0] for city in cities]

    def insert_bst():
        tree = BST()
        for distance, city_name, population, _ in cities:
            tree.insert(distance, city_name, population)

    def search_bst():
        tree = BST()
        for distance, city_name, population, _ in cities:
            tree.insert(distance, city_name, population)
        for key in keys:
            tree.search(key)

    def delete_bst():
        tree = BST()
        for distance, city_name, population, _ in cities:
            tree.insert(distance, city_name, population)
        for key in keys:
            tree.delete(key)

    def insert_avl():
        tree = AVLTree()
        for distance, city_name, population, _ in cities:
            tree.insert(distance, city_name, population)

    def search_avl():
        tree = AVLTree()
        for distance, city_name, population, _ in cities:
            tree.insert(distance, city_name, population)
        for key in keys:
            tree.search(key)

    def delete_avl():
        tree = AVLTree()
        for distance, city_name, population, _ in cities:
            tree.insert(distance, city_name, population)
        for key in keys:
            tree.delete(key)

    def insert_hash():
        table = HashTable()
        for _distance, city_name, _population, payload in cities:
            table.insert(city_name, payload)

    def search_hash():
        table = HashTable()
        for _distance, city_name, _population, payload in cities:
            table.insert(city_name, payload)
        for _distance, city_name, _population, _payload in cities:
            table.search(city_name)

    def delete_hash():
        table = HashTable()
        for _distance, city_name, _population, payload in cities:
            table.insert(city_name, payload)
        for _distance, city_name, _population, _payload in cities:
            table.delete(city_name)

    def insert_heap():
        heap = MinHeap()
        for distance, city_name, _population, _ in cities:
            heap.insert(distance, city_name)

    def extract_heap():
        heap = MinHeap()
        for distance, city_name, _population, _ in cities:
            heap.insert(distance, city_name)
        while heap.extract_min() is not None:
            pass

    if name == "BST":
        return {
            "insert": time_operation(insert_bst),
            "search": time_operation(search_bst),
            "delete": time_operation(delete_bst),
        }
    if name == "AVL":
        return {
            "insert": time_operation(insert_avl),
            "search": time_operation(search_avl),
            "delete": time_operation(delete_avl),
        }
    if name == "Hash Table":
        return {
            "insert": time_operation(insert_hash),
            "search": time_operation(search_hash),
            "delete": time_operation(delete_hash),
        }
    return {
        "insert": time_operation(insert_heap),
        "extract_all": time_operation(extract_heap),
    }


def run_benchmarks() -> dict[int, dict[str, dict[str, float]]]:
    results: dict[int, dict[str, dict[str, float]]] = {}
    for size in SIZES:
        cities = generate_cities(size)
        results[size] = {
            "BST": benchmark_structure("BST", cities),
            "AVL": benchmark_structure("AVL", cities),
            "Hash Table": benchmark_structure("Hash Table", cities),
            "Min-Heap": benchmark_structure("Min-Heap", cities),
        }
    return results


def print_results(results: dict[int, dict[str, dict[str, float]]]) -> None:
    print(f"{'n':>6} {'Structure':<12} {'Insert (s)':>12} {'Search (s)':>12} {'Delete (s)':>12} {'Extract (s)':>12}")
    for size, structures in results.items():
        for structure, timings in structures.items():
            print(
                f"{size:>6} {structure:<12} "
                f"{timings.get('insert', 0):>12.5f} "
                f"{timings.get('search', 0):>12.5f} "
                f"{timings.get('delete', 0):>12.5f} "
                f"{timings.get('extract_all', 0):>12.5f}"
            )


if __name__ == "__main__":
    print_results(run_benchmarks())
