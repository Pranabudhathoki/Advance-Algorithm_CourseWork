"""Task 5 – Correctness tests."""

from __future__ import annotations

import sys
from pathlib import Path

_TASK2 = Path(__file__).resolve().parent.parent / "task2"
if str(_TASK2) not in sys.path:
    sys.path.insert(0, str(_TASK2))

from bfs_concurrent import ConcurrentBFS
from bfs_sequential import bfs_sequential
from graph import Graph


def test_task5() -> None:
    graph = Graph(directed=True)
    graph.add_edge("A", "B", 1)
    graph.add_edge("A", "C", 1)
    graph.add_edge("B", "D", 1)
    graph.add_edge("C", "D", 1)

    sequential = bfs_sequential(graph, "A")
    parallel = ConcurrentBFS(thread_count=4).traverse(graph, "A")

    assert set(sequential) == set(parallel)
    assert len(sequential) == 4
    print("Task 5 correctness tests passed.")


if __name__ == "__main__":
    test_task5()
