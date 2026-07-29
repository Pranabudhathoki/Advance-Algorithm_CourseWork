# Task 5 – Concurrent BFS with mutex-protected visited set.

from __future__ import annotations

import queue
import sys
import threading
from pathlib import Path

_TASK2 = Path(__file__).resolve().parent.parent / "task2"
if str(_TASK2) not in sys.path:
    sys.path.insert(0, str(_TASK2))

from graph import Graph


class ConcurrentBFS:
    def __init__(self, thread_count: int = 4):
        self.thread_count = max(1, thread_count)

    def traverse(self, graph: Graph, start: str) -> list[str]:
        if start not in graph.adj:
            return []

        visited: set[str] = set()
        order: list[str] = []
        lock = threading.Lock()
        work_queue: queue.Queue[str | None] = queue.Queue()
        pending = 1
        stop_sent = False

        with lock:
            visited.add(start)
        work_queue.put(start)

        def worker() -> None:
            nonlocal pending, stop_sent
            while True:
                node = work_queue.get()
                try:
                    if node is None:
                        return

                    new_neighbours: list[str] = []
                    for neighbour, _weight in graph.neighbours(node):
                        with lock:
                            if neighbour not in visited:
                                visited.add(neighbour)
                                new_neighbours.append(neighbour)

                    with lock:
                        order.append(node)

                    for neighbour in new_neighbours:
                        with lock:
                            pending += 1
                        work_queue.put(neighbour)

                    with lock:
                        pending -= 1
                        if pending == 0 and not stop_sent:
                            stop_sent = True
                            for _ in range(self.thread_count):
                                work_queue.put(None)
                finally:
                    work_queue.task_done()

        threads = [threading.Thread(target=worker) for _ in range(self.thread_count)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        return order


# Task 5 – Concurrent BFS with mutex-protected visited set.

# from __future__ import annotations

# import queue
# import threading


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


# # --- Concurrent BFS Implementation ---
# class ConcurrentBFS:
#     def __init__(self, thread_count: int = 4):
#         self.thread_count = max(1, thread_count)

#     def traverse(self, graph: Graph, start: str) -> list[str]:
#         if start not in graph.adj:
#             return []

#         visited: set[str] = set()
#         order: list[str] = []
#         lock = threading.Lock()
#         work_queue: queue.Queue[str | None] = queue.Queue()
#         pending = 1
#         stop_sent = False

#         with lock:
#             visited.add(start)
#         work_queue.put(start)

#         def worker() -> None:
#             nonlocal pending, stop_sent
#             while True:
#                 node = work_queue.get()
#                 try:
#                     if node is None:
#                         return

#                     new_neighbours: list[str] = []
#                     for neighbour, _weight in graph.neighbours(node):
#                         with lock:
#                             if neighbour not in visited:
#                                 visited.add(neighbour)
#                                 new_neighbours.append(neighbour)

#                     with lock:
#                         order.append(node)

#                     for neighbour in new_neighbours:
#                         with lock:
#                             pending += 1
#                         work_queue.put(neighbour)

#                     with lock:
#                         pending -= 1
#                         if pending == 0 and not stop_sent:
#                             stop_sent = True
#                             for _ in range(self.thread_count):
#                                 work_queue.put(None)
#                 finally:
#                     work_queue.task_done()

#         threads = [
#             threading.Thread(target=worker) for _ in range(self.thread_count)
#         ]
#         for thread in threads:
#             thread.start()
#         for thread in threads:
#             thread.join()

#         return order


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
#     bfs = ConcurrentBFS(thread_count=4)
#     traversal_order = bfs.traverse(g, start_node)

#     print("=== Concurrent BFS Traversal (4 Worker Threads) ===")
#     print(f"Start Node: '{start_node}'")
#     print(f"Total Nodes Visited: {len(traversal_order)}")
#     print(f"Traversal Order: {' -> '.join(traversal_order)}")