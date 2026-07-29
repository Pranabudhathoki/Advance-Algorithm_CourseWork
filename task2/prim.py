# Task 2 – Prim's algorithm for minimum spanning tree.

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


# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    # Create an undirected network graph
    g = Graph(directed=False)
    g.add_edge("Kathmandu", "Lalitpur", 5.0)
    g.add_edge("Kathmandu", "Bhaktapur", 13.0)
    g.add_edge("Lalitpur", "Bhaktapur", 10.0)
    g.add_edge("Lalitpur", "Pokhara", 200.0)
    g.add_edge("Bhaktapur", "Pokhara", 180.0)

    mst_edges = prim_mst(g)

    print("=== Minimum Spanning Tree (Prim's Algorithm) ===")
    total_cost = 0.0
    for src, dst, weight in mst_edges:
        print(f"Connection: {src:10s} <---> {dst:10s} | Weight: {weight} km")
        total_cost += weight

    print("-" * 50)
    print(f"Total MST Weight/Cost: {total_cost} km")