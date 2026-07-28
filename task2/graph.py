"""Task 2 – Graph representation (adjacency list)."""

from __future__ import annotations


class Graph:
    """Sparse graph stored as an adjacency list."""

    def __init__(self, directed: bool = True):
        self.directed = directed
        self.adj: dict[str, list[tuple[str, float]]] = {}

    def add_vertex(self, name: str) -> None:
        if name not in self.adj:
            self.adj[name] = []

    def add_edge(self, src: str, dst: str, weight: float) -> None:
        self.add_vertex(src)
        self.add_vertex(dst)
        self.adj[src].append((dst, weight))
        if not self.directed:
            self.adj[dst].append((src, weight))

    def neighbours(self, vertex: str) -> list[tuple[str, float]]:
        return self.adj.get(vertex, [])
