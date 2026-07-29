# Task 5 – Sequential BFS graph traversal.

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


# Task 5 – Sequential BFS graph traversal.

# from __future__ import annotations

# from collections import deque


# # --- Local Graph Class (for standalone execution) ---
# class Graph:
#     """Sparse graph stored as an adjacency list."""

#     def __init__(self, directed: bool = False):
#         self.directed = directed
#         self.adj: dict[str, list[tuple[str, float]]] = {}

#     def add_vertex(self, name: str) -> None:
#         if name not in self.adj:
#             self.adj[name] = []

#     def add_edge(self, src: str, dst: str, weight: float = 1.0) -> None:
#         self.add_vertex(src)
#         self.add_vertex(dst)
#         self.adj[src].append((dst, weight))
#         if not self.directed:
#             self.adj[dst].append((src, weight))

#     def neighbours(self, vertex: str) -> list[tuple[str, float]]:
#         return self.adj.get(vertex, [])


# # --- Sequential BFS Algorithm ---
# def bfs_sequential(graph: Graph, start: str) -> list[str]:
#     if start not in graph.adj:
#         return []

#     visited: set[str] = set()
#     order: list[str] = []
#     work: deque[str] = deque([start])
#     visited.add(start)

#     while work:
#         node = work.popleft()
#         order.append(node)
#         for neighbour, _weight in graph.neighbours(node):
#             if neighbour not in visited:
#                 visited.add(neighbour)
#                 work.append(neighbour)

#     return order


# # --- Driver Code (Execution Section) ---
# if __name__ == "__main__":
#     g = Graph(directed=False)

#     # Build sample graph structure
#     g.add_edge("A", "B")
#     g.add_edge("A", "C")
#     g.add_edge("B", "D")
#     g.add_edge("B", "E")
#     g.add_edge("C", "F")
#     g.add_edge("E", "F")

#     start_node = "A"
#     traversal_order = bfs_sequential(g, start_node)

#     print("=== Sequential BFS Traversal ===")
#     print(f"Start Node: '{start_node}'")
#     print(f"Traversal Order: {' -> '.join(traversal_order)}")
