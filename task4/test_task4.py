"""Task 4 – Correctness tests."""

from greedy_ffd import greedy_ffd
from models import Item, solution_bin_count
from simulated_annealing import simulated_annealing


def test_task4() -> None:
    capacity = (10, 10, 10)
    items = [
        Item("A", (4, 3, 2)),
        Item("B", (3, 5, 1)),
        Item("C", (2, 2, 6)),
        Item("D", (5, 1, 1)),
    ]
    greedy = greedy_ffd(items, capacity)
    improved = simulated_annealing(items, capacity, iterations=200)
    assert solution_bin_count(greedy) >= 1
    assert solution_bin_count(improved) <= solution_bin_count(greedy)
    print("Task 4 correctness tests passed.")


if __name__ == "__main__":
    test_task4()
