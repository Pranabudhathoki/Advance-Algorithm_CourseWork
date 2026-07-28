"""Task 2 – Correctness tests for graph algorithms."""

from bellman_ford import bellman_ford
from dijkstra import dijkstra, reconstruct_path
from graph import Graph
from prim import prim_mst


def test_task2() -> None:
    graph = Graph(directed=True)
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "D", 3)
    graph.add_edge("C", "B", 1)
    graph.add_edge("C", "D", 5)

    distances, previous = dijkstra(graph, "A")
    assert distances["D"] == 6
    assert reconstruct_path(previous, "D") == ["A", "C", "B", "D"]

    undirected = Graph(directed=False)
    undirected.add_edge("A", "B", 1)
    undirected.add_edge("B", "C", 2)
    undirected.add_edge("C", "D", 1)
    assert len(prim_mst(undirected)) == 3

    negative_graph = Graph()
    negative_graph.add_edge("S", "A", 1)
    negative_graph.add_edge("A", "B", -2)
    negative_graph.add_edge("B", "T", 1)
    dist, has_cycle = bellman_ford(negative_graph, "S")
    assert not has_cycle and dist["T"] == 0

    print("Task 2 correctness tests passed.")


if __name__ == "__main__":
    test_task2()
