"""Task 2 – Benchmark Dijkstra, Prim, and Bellman-Ford."""

from __future__ import annotations

import random
import time

from bellman_ford import bellman_ford
from dijkstra import dijkstra
from graph import Graph
from prim import prim_mst

SIZES = [50, 200, 500]
RUNS = 5


def build_graph(node_count: int, directed: bool = True) -> Graph:
    random.seed(42)
    graph = Graph(directed=directed)
    for index in range(node_count):
        graph.add_vertex(f"V{index}")
    for index in range(node_count):
        for _ in range(3):
            target = random.randint(0, node_count - 1)
            if target != index:
                graph.add_edge(f"V{index}", f"V{target}", random.uniform(1.0, 10.0))
    return graph


def time_algorithm(operation, runs: int = RUNS) -> float:
    total = 0.0
    for _ in range(runs):
        start = time.perf_counter()
        operation()
        total += time.perf_counter() - start
    return total / runs


def run_benchmarks() -> dict[int, dict[str, float]]:
    results: dict[int, dict[str, float]] = {}
    for size in SIZES:
        directed = build_graph(size, directed=True)
        undirected = build_graph(size, directed=False)
        results[size] = {
            "Dijkstra": time_algorithm(lambda: dijkstra(directed, "V0")),
            "Prim": time_algorithm(lambda: prim_mst(undirected)),
            "Bellman-Ford": time_algorithm(lambda: bellman_ford(directed, "V0")),
        }
    return results


def print_results(results: dict[int, dict[str, float]]) -> None:
    print(f"{'n':>6} {'Dijkstra (s)':>14} {'Prim (s)':>14} {'Bellman-Ford (s)':>18}")
    for size, timings in results.items():
        print(
            f"{size:>6} {timings['Dijkstra']:>14.5f} "
            f"{timings['Prim']:>14.5f} {timings['Bellman-Ford']:>18.5f}"
        )


if __name__ == "__main__":
    print_results(run_benchmarks())
