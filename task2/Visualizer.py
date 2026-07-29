# Step-by-Step Execution Trace Visualizer

from math import inf
import heapq

# 1. Define 4-Node Test Graph
nodes = ["A", "B", "C", "D"]
graph = {
    "A": [("B", 2.0), ("C", 4.0)],
    "B": [("A", 2.0), ("C", 1.0), ("D", 5.0)],
    "C": [("A", 4.0), ("B", 1.0), ("D", 3.0)],
    "D": [("B", 5.0), ("C", 3.0)],
}

def trace_dijkstra(start_node: str):
    print("=" * 75)
    print(f"   STEP-BY-STEP DIJKSTRA EXECUTION TRACE (Start Node: {start_node})")
    print("=" * 75)
    
    distances = {node: inf for node in nodes}
    previous = {node: None for node in nodes}
    distances[start_node] = 0.0
    
    pq = [(0.0, start_node)]
    visited = set()
    step = 0

    # Header
    print(f"{'Step':<6} | {'Popped Node':<12} | {'Visited':<15} | {'Distances Dict':<30}")
    print("-" * 75)

    while pq:
        step += 1
        curr_dist, curr_node = heapq.heappop(pq)

        if curr_node in visited:
            continue

        visited.add(curr_node)

        # Print current step state
        dist_str = ", ".join([f"{k}:{v}" if v != inf else f"{k}:∞" for k, v in distances.items()])
        print(f"{step:<6} | {f'{curr_node} (dist={curr_dist})':<12} | {str(list(visited)):<15} | {{{dist_str}}}")

        # Relaxation Step
        for neighbor, weight in graph[curr_node]:
            if neighbor not in visited:
                new_dist = curr_dist + weight
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = curr_node
                    heapq.heappush(pq, (new_dist, neighbor))

    print("-" * 75)
    print("\nFINAL SHORTEST PATHS & DISTANCES:")
    for target in nodes:
        path = []
        curr = target
        while curr:
            path.append(curr)
            curr = previous[curr]
        path.reverse()
        print(f"Path to {target}: {' -> '.join(path)} (Distance: {distances[target]})")


if __name__ == "__main__":
    trace_dijkstra("A")