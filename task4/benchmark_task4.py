"""Task 4 – Benchmark greedy FFD vs simulated annealing."""

from __future__ import annotations

import random
import time

from greedy_ffd import greedy_ffd
from models import Item, solution_bin_count
from simulated_annealing import simulated_annealing

SIZES = [10, 20, 50, 100]
BIN_CAPACITY = (10, 10, 10)
RUNS = 3


def generate_items(count: int) -> list[Item]:
    random.seed(42)
    items = []
    for index in range(count):
        items.append(
            Item(
                name=f"I{index}",
                demands=(
                    random.randint(1, 5),
                    random.randint(1, 5),
                    random.randint(1, 5),
                ),
            )
        )
    return items


def run_benchmarks() -> dict[int, dict[str, float | int]]:
    results: dict[int, dict[str, float | int]] = {}
    for size in SIZES:
        items = generate_items(size)
        greedy_start = time.perf_counter()
        greedy_bins = greedy_ffd(items, BIN_CAPACITY)
        greedy_time = time.perf_counter() - greedy_start

        sa_start = time.perf_counter()
        sa_bins = simulated_annealing(items, BIN_CAPACITY, iterations=300)
        sa_time = time.perf_counter() - sa_start

        results[size] = {
            "greedy_bins": solution_bin_count(greedy_bins),
            "sa_bins": solution_bin_count(sa_bins),
            "greedy_time": greedy_time,
            "sa_time": sa_time,
        }
    return results


def print_results(results: dict[int, dict[str, float | int]]) -> None:
    print(f"{'n':>6} {'Greedy bins':>12} {'SA bins':>10} {'Greedy (s)':>12} {'SA (s)':>10}")
    for size, row in results.items():
        print(
            f"{size:>6} {row['greedy_bins']:>12} {row['sa_bins']:>10} "
            f"{row['greedy_time']:>12.5f} {row['sa_time']:>10.5f}"
        )


if __name__ == "__main__":
    print_results(run_benchmarks())
