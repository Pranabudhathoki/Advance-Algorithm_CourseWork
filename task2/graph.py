# Task 2 – Graph representation (adjacency list).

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


# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    # Create an undirected graph representing city connections
    graph = Graph(directed=False)

    print("--- Adding Cities and Distance Edges ---")
    graph.add_edge("Kathmandu", "Lalitpur", 5.2)
    graph.add_edge("Kathmandu", "Bhaktapur", 12.8)
    graph.add_edge("Lalitpur", "Pokhara", 200.0)

    # 1. Print all vertices and their adjacency lists
    print("\n--- Adjacency List Structure ---")
    for city, edges in graph.adj.items():
        print(f"{city}: {edges}")

    # 2. Query neighbors for a specific city
    query_city = "Kathmandu"
    print(f"\n--- Neighbors of {query_city} ---")
    for neighbor, weight in graph.neighbours(query_city):
        print(f"-> Destination: {neighbor}, Distance: {weight} km")