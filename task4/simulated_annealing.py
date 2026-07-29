# Task 4 – Heuristic 2: Simulated Annealing.

from __future__ import annotations

from dataclasses import dataclass, field
import math
import random


# --- Supporting Data Models ---
@dataclass
class Item:
    name: str
    demands: tuple[int, ...]


def total_demand(item: Item) -> float:
    return sum(item.demands)


class Bin:
    """Representation of a multi-dimensional Bin/Container."""

    def __init__(
        self,
        capacity: tuple[int, ...],
        items: list[Item] | None = None,
    ):
        self.capacity = capacity
        self.items: list[Item] = list(items) if items else []
        self.used: tuple[int, ...] = tuple(
            sum(item.demands[d] for item in self.items)
            for d in range(len(capacity))
        )

    def can_fit(self, item: Item) -> bool:
        return all(
            self.used[d] + item.demands[d] <= self.capacity[d]
            for d in range(len(self.capacity))
        )

    def add(self, item: Item) -> None:
        self.items.append(item)
        self.used = tuple(
            self.used[d] + item.demands[d] for d in range(len(self.capacity))
        )

    def __repr__(self) -> str:
        names = [item.name for item in self.items]
        return f"Bin(Used={list(self.used)}/{list(self.capacity)}, Items={names})"


def solution_bin_count(bins: list[Bin]) -> int:
    return len([b for b in bins if b.items])


# --- Initial Solution Generator (Greedy FFD) ---
def greedy_ffd(items: list[Item], bin_capacity: tuple[int, ...]) -> list[Bin]:
    sorted_items = sorted(items, key=total_demand, reverse=True)
    bins: list[Bin] = []

    for item in sorted_items:
        placed = False
        for bin_obj in bins:
            if bin_obj.can_fit(item):
                bin_obj.add(item)
                placed = True
                break
        if not placed:
            new_bin = Bin(capacity=bin_capacity)
            new_bin.add(item)
            bins.append(new_bin)

    return bins


# --- Simulated Annealing Algorithm ---
def _random_neighbour(
    bins: list[Bin], bin_capacity: tuple[int, ...]
) -> list[Bin]:
    if not bins:
        return []

    source_idx = random.randrange(len(bins))
    if not bins[source_idx].items:
        return [bin_obj for bin_obj in bins if bin_obj.items]

    item_idx = random.randrange(len(bins[source_idx].items))
    item = bins[source_idx].items.pop(item_idx)
    bins[source_idx].used = tuple(
        bins[source_idx].used[d] - item.demands[d]
        for d in range(len(bin_capacity))
    )

    non_empty = [b for b in bins if b.items]
    target = (
        random.choice(non_empty) if non_empty else Bin(capacity=bin_capacity)
    )
    if target.can_fit(item):
        target.add(item)
    else:
        new_bin = Bin(capacity=bin_capacity)
        new_bin.add(item)
        bins.append(new_bin)

    return [b for b in bins if b.items]


def simulated_annealing(
    items: list[Item],
    bin_capacity: tuple[int, ...],
    iterations: int = 500,
    start_temp: float = 1.0,
    cooling: float = 0.995,
) -> list[Bin]:
    current = greedy_ffd(items, bin_capacity)
    best = current
    best_count = solution_bin_count(best)
    temperature = start_temp

    for _ in range(iterations):
        candidate = _random_neighbour(
            [
                Bin(capacity=bin_capacity, items=list(b.items))
                for b in current
            ],
            bin_capacity,
        )
        candidate_count = solution_bin_count(candidate)
        current_count = solution_bin_count(current)
        delta = candidate_count - current_count

        if delta < 0 or random.random() < math.exp(
            -delta / max(temperature, 1e-9)
        ):
            current = candidate
            if candidate_count < best_count:
                best = candidate
                best_count = candidate_count

        temperature *= cooling

    return best


# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    # Capacity: (10 Cores, 16 GB RAM)
    capacity = (10, 16)

    # Sample workloads
    sample_items = [
        Item(name="Task_A", demands=(4, 8)),
        Item(name="Task_B", demands=(6, 4)),
        Item(name="Task_C", demands=(2, 4)),
        Item(name="Task_D", demands=(5, 10)),
        Item(name="Task_E", demands=(3, 2)),
        Item(name="Task_F", demands=(4, 6)),
    ]

    print("=== Initial FFD Solution ===")
    initial_solution = greedy_ffd(sample_items, capacity)
    print(f"Initial Bins Used: {len(initial_solution)}")

    print("\n=== Running Simulated Annealing ===")
    best_solution = simulated_annealing(
        sample_items,
        bin_capacity=capacity,
        iterations=1000,
        start_temp=2.0,
        cooling=0.99,
    )

    print(f"Optimal Bins Used: {len(best_solution)}\n")
    for i, b in enumerate(best_solution, 1):
        print(f"Bin #{i}: {b}")