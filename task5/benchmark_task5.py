"""Task 5 – Benchmark sequential vs concurrent BFS."""

from __future__ import annotations

import random
import sys
import time
from pathlib import Path

_TASK2 = Path(__file__).resolve().parent.parent / "task2"
if str(_TASK2) not in sys.path:
    sys.path.insert(0, str(_TASK2))

from bfs_concurrent import ConcurrentBFS
from bfs_sequential import bfs_sequential
from graph import Graph

NODE_COUNT = 1000
THREAD_COUNTS = [1, 2, 4, 8]
RUNS = 5


def build_test_graph(node_count: int) -> Graph:
    random.seed(42)
    graph = Graph(directed=False)
    for index in range(node_count):
        graph.add_vertex(f"N{index}")
    for index in range(node_count - 1):
        graph.add_edge(f"N{index}", f"N{index + 1}", 1.0)
        if index % 10 == 0 and index + 10 < node_count:
            graph.add_edge(f"N{index}", f"N{index + 10}", 1.0)
    return graph


def benchmark_bfs(graph: Graph, start: str, threads: int) -> float:
    total = 0.0
    for _ in range(RUNS):
        start_time = time.perf_counter()
        if threads <= 1:
            bfs_sequential(graph, start)
        else:
            ConcurrentBFS(thread_count=threads).traverse(graph, start)
        total += time.perf_counter() - start_time
    return total / RUNS


def run_benchmarks() -> dict[int, float]:
    graph = build_test_graph(NODE_COUNT)
    return {threads: benchmark_bfs(graph, "N0", threads) for threads in THREAD_COUNTS}


def print_results(results: dict[int, float]) -> None:
    baseline = results[1]
    print(f"{'Threads':>8} {'Time (s)':>12} {'Speedup':>10}")
    for threads, elapsed in results.items():
        speedup = baseline / elapsed if elapsed > 0 else 0.0
        print(f"{threads:>8} {elapsed:>12.5f} {speedup:>10.2f}x")


if __name__ == "__main__":
    print_results(run_benchmarks())
