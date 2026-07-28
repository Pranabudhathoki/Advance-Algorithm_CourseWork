"""Task 4 – Heuristic 1: Greedy First-Fit Decreasing."""

from __future__ import annotations

from models import Bin, Item, total_demand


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
