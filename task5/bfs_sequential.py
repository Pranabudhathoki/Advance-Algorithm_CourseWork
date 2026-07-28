"""Task 5 – Sequential BFS graph traversal."""

from __future__ import annotations

import sys
from collections import deque
from pathlib import Path

_TASK2 = Path(__file__).resolve().parent.parent / "task2"
if str(_TASK2) not in sys.path:
    sys.path.insert(0, str(_TASK2))

from graph import Graph


def bfs_sequential(graph: Graph, start: str) -> list[str]:
    if start not in graph.adj:
        return []

    visited: set[str] = set()
    order: list[str] = []
    work: deque[str] = deque([start])
    visited.add(start)

    while work:
        node = work.popleft()
        order.append(node)
        for neighbour, _weight in graph.neighbours(node):
            if neighbour not in visited:
                visited.add(neighbour)
                work.append(neighbour)

    return order
