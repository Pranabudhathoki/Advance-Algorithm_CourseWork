"""Task 2 – Prim's algorithm for minimum spanning tree."""

from __future__ import annotations

import heapq

from graph import Graph


def prim_mst(graph: Graph) -> list[tuple[str, str, float]]:
    if not graph.adj:
        return []

    start = next(iter(graph.adj))
    visited = {start}
    edges: list[tuple[str, str, float]] = []
    heap: list[tuple[float, str, str]] = []

    for neighbour, weight in graph.neighbours(start):
        heapq.heappush(heap, (weight, start, neighbour))

    while heap and len(visited) < len(graph.adj):
        weight, src, dst = heapq.heappop(heap)
        if dst in visited:
            continue
        visited.add(dst)
        edges.append((src, dst, weight))
        for neighbour, edge_weight in graph.neighbours(dst):
            if neighbour not in visited:
                heapq.heappush(heap, (edge_weight, dst, neighbour))
    return edges
