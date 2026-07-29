# Task 2 – Bellman-Ford algorithm with negative-cycle detection.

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

# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    # Test 1: Standard Graph without Negative Cycles
    print("=== Test 1: Graph without Negative Cycles ===")
    g1 = Graph(directed=True)
    g1.add_edge("A", "B", 4.0)
    g1.add_edge("A", "C", 2.0)
    g1.add_edge("B", "C", -1.0)
    g1.add_edge("C", "D", 2.0)

    distances, has_neg_cycle = bellman_ford(g1, "A")
    print(f"Has Negative Cycle? {has_neg_cycle}")
    print("Shortest distances from 'A':")
    for city, dist in distances.items():
        print(f"  To {city}: {dist}")

    # Test 2: Graph with a Negative Cycle
    print("\n=== Test 2: Graph with a Negative Cycle ===")
    g2 = Graph(directed=True)
    g2.add_edge("A", "B", 1.0)
    g2.add_edge("B", "C", -3.0)
    g2.add_edge("C", "A", 1.0)  # Cycle: A -> B -> C -> A = 1 - 3 + 1 = -1

    distances, has_neg_cycle = bellman_ford(g2, "A")
    print(f"Has Negative Cycle? {has_neg_cycle}")