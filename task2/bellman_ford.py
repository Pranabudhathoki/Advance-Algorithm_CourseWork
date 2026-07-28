"""Task 2 – Bellman-Ford algorithm with negative-cycle detection."""

from __future__ import annotations

from math import inf

from graph import Graph


def bellman_ford(graph: Graph, source: str) -> tuple[dict[str, float], bool]:
    vertices = list(graph.adj.keys())
    distances = {vertex: inf for vertex in vertices}
    distances[source] = 0.0

    edge_list: list[tuple[str, str, float]] = []
    for src, neighbours in graph.adj.items():
        for dst, weight in neighbours:
            edge_list.append((src, dst, weight))

    for _ in range(len(vertices) - 1):
        updated = False
        for src, dst, weight in edge_list:
            if distances[src] + weight < distances[dst]:
                distances[dst] = distances[src] + weight
                updated = True
        if not updated:
            break

    for src, dst, weight in edge_list:
        if distances[src] + weight < distances[dst]:
            return distances, True
    return distances, False
