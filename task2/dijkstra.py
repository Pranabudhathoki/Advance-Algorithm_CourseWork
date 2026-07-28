"""Task 2 – Dijkstra's algorithm for shortest paths."""

from __future__ import annotations

import heapq
from math import inf

from graph import Graph


def dijkstra(graph: Graph, source: str) -> tuple[dict[str, float], dict[str, str | None]]:
    distances: dict[str, float] = {vertex: inf for vertex in graph.adj}
    previous: dict[str, str | None] = {vertex: None for vertex in graph.adj}
    distances[source] = 0.0
    priority_queue: list[tuple[float, str]] = [(0.0, source)]

    while priority_queue:
        current_distance, node = heapq.heappop(priority_queue)
        if current_distance > distances[node]:
            continue
        for neighbour, weight in graph.neighbours(node):
            new_distance = current_distance + weight
            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = node
                heapq.heappush(priority_queue, (new_distance, neighbour))
    return distances, previous


def reconstruct_path(previous: dict[str, str | None], target: str) -> list[str]:
    path: list[str] = []
    current: str | None = target
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path
