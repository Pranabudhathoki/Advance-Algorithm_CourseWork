"""Task 3 – Backtracking: Hamiltonian Path / Cycle."""

from __future__ import annotations


def hamiltonian_path(graph: dict[str, list[str]], start: str) -> list[str] | None:
    vertices = list(graph.keys())
    if start not in graph:
        return None

    visited: set[str] = set()
    path: list[str] = []

    def backtrack(current: str) -> bool:
        visited.add(current)
        path.append(current)
        if len(path) == len(vertices):
            return True
        for neighbour in graph[current]:
            if neighbour not in visited and backtrack(neighbour):
                return True
        path.pop()
        visited.remove(current)
        return False

    return path if backtrack(start) else None


def hamiltonian_cycle(graph: dict[str, list[str]], start: str) -> list[str] | None:
    path = hamiltonian_path(graph, start)
    if path is None:
        return None
    if start in graph.get(path[-1], []):
        return path + [start]
    return None
