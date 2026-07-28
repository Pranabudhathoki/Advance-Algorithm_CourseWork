"""Task 3 – Correctness tests for all three algorithmic strategies."""

from hamiltonian import hamiltonian_cycle, hamiltonian_path
from min_platforms import min_platforms
from word_break import word_break


def test_task3() -> None:
    can_break, count = word_break("leetcode", {"leet", "code"})
    assert can_break and count == 1

    can_break, count = word_break("applepenapple", {"apple", "pen"})
    assert can_break and count == 1

    assert min_platforms([900, 940, 950, 1100, 1500, 1800], [910, 1200, 1120, 1130, 1900, 2000]) == 3

    graph = {
        "A": ["B", "D"],
        "B": ["A", "C"],
        "C": ["B", "D"],
        "D": ["C", "A"],
    }
    path = hamiltonian_path(graph, "A")
    assert path is not None and len(path) == 4

    cycle = hamiltonian_cycle(graph, "A")
    assert cycle is not None and cycle[0] == cycle[-1] == "A"

    print("Task 3 correctness tests passed.")


if __name__ == "__main__":
    test_task3()
