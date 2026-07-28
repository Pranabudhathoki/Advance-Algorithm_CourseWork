"""Task 4 – Multi-dimensional bin packing data models."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Item:
    name: str
    demands: tuple[int, ...]


@dataclass
class Bin:
    capacity: tuple[int, ...]
    items: list[Item] = field(default_factory=list)
    used: tuple[int, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if not self.used:
            self.used = tuple(0 for _ in self.capacity)

    def can_fit(self, item: Item) -> bool:
        return all(self.used[d] + item.demands[d] <= self.capacity[d] for d in range(len(self.capacity)))

    def add(self, item: Item) -> None:
        self.items.append(item)
        self.used = tuple(self.used[d] + item.demands[d] for d in range(len(self.capacity)))


def total_demand(item: Item) -> int:
    return sum(item.demands)


def solution_bin_count(bins: list[Bin]) -> int:
    return len(bins)
