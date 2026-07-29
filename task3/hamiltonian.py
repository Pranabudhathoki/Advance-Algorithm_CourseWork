# Task 3 – Backtracking: Hamiltonian Path / Cycle.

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


# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    # Test Graph 1: Has a valid Hamiltonian Cycle (A -> B -> C -> D -> A)
    sample_graph = {
        "A": ["B", "D"],
        "B": ["A", "C"],
        "C": ["B", "D"],
        "D": ["C", "A"],
    }

    start_vertex = "A"

    print("=== Test 1: Cyclic Graph ===")
    path = hamiltonian_path(sample_graph, start_vertex)
    cycle = hamiltonian_cycle(sample_graph, start_vertex)

    print(f"Hamiltonian Path from '{start_vertex}': {path}")
    print(f"Hamiltonian Cycle from '{start_vertex}': {cycle}")

    print("\n" + "=" * 40 + "\n")

    # Test Graph 2: Has a Path (A -> B -> C) but NO Cycle back to A
    path_only_graph = {
        "A": ["B"],
        "B": ["A", "C"],
        "C": ["B"],
    }

    print("=== Test 2: Line Graph (Path Only, No Cycle) ===")
    path2 = hamiltonian_path(path_only_graph, "A")
    cycle2 = hamiltonian_cycle(path_only_graph, "A")

    print(f"Hamiltonian Path from 'A': {path2}")
    print(f"Hamiltonian Cycle from 'A': {cycle2}")