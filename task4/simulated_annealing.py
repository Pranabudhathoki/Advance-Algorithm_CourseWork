"""Task 4 – Heuristic 2: Simulated Annealing."""

from __future__ import annotations

import math
import random

from greedy_ffd import greedy_ffd
from models import Bin, Item, solution_bin_count


def _random_neighbour(bins: list[Bin], bin_capacity: tuple[int, ...]) -> list[Bin]:
    if not bins:
        return []

    source_idx = random.randrange(len(bins))
    if not bins[source_idx].items:
        return [bin_obj for bin_obj in bins if bin_obj.items]

    item_idx = random.randrange(len(bins[source_idx].items))
    item = bins[source_idx].items.pop(item_idx)
    bins[source_idx].used = tuple(
        bins[source_idx].used[d] - item.demands[d] for d in range(len(bin_capacity))
    )

    non_empty = [b for b in bins if b.items]
    target = random.choice(non_empty) if non_empty else Bin(capacity=bin_capacity)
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
            [Bin(capacity=bin_capacity, items=list(b.items)) for b in current],
            bin_capacity,
        )
        candidate_count = solution_bin_count(candidate)
        current_count = solution_bin_count(current)
        delta = candidate_count - current_count

        if delta < 0 or random.random() < math.exp(-delta / max(temperature, 1e-9)):
            current = candidate
            if candidate_count < best_count:
                best = candidate
                best_count = candidate_count

        temperature *= cooling

    return best
