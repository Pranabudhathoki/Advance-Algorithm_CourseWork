"""Task 1 – Plot benchmark results for data structure comparison."""

from __future__ import annotations

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

from benchmark_task1 import run_benchmarks


def plot_results(results: dict[int, dict[str, dict[str, float]]]) -> None:
    if plt is None:
        print("matplotlib is not installed; run: pip install matplotlib")
        return

    sizes = sorted(results.keys())
    structures = ["BST", "AVL", "Hash Table"]

    for operation, title in [
        ("insert", "Insert time vs number of cities (n)"),
        ("search", "Search time vs number of cities (n)"),
        ("delete", "Delete time vs number of cities (n)"),
    ]:
        plt.figure(figsize=(8, 5))
        for structure in structures:
            times = [results[size][structure][operation] for size in sizes]
            plt.plot(sizes, times, marker="o", label=structure)
        plt.xlabel("n")
        plt.ylabel("Time (seconds)")
        plt.title(title)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"task1_{operation}.png")
        plt.close()

    plt.figure(figsize=(8, 5))
    for label, key in [("Insert", "insert"), ("Extract-all", "extract_all")]:
        times = [results[size]["Min-Heap"][key] for size in sizes]
        plt.plot(sizes, times, marker="o", label=label)
    plt.xlabel("n")
    plt.ylabel("Time (seconds)")
    plt.title("Min-Heap insert vs extract-all time")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("task1_heap.png")
    plt.close()
    print("Saved task1_insert.png, task1_search.png, task1_delete.png, task1_heap.png")


if __name__ == "__main__":
    plot_results(run_benchmarks())
