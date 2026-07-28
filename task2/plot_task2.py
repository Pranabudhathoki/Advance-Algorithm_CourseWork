"""Task 2 – Plot algorithm runtime vs graph size."""

from __future__ import annotations

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

from benchmark_task2 import run_benchmarks


def plot_results(results: dict[int, dict[str, float]]) -> None:
    if plt is None:
        print("matplotlib is not installed; run: pip install matplotlib")
        return

    sizes = sorted(results.keys())
    plt.figure(figsize=(8, 5))
    for algorithm in ["Dijkstra", "Prim", "Bellman-Ford"]:
        times = [results[size][algorithm] for size in sizes]
        plt.plot(sizes, times, marker="o", label=algorithm)
    plt.xlabel("Graph size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Algorithm runtime vs graph size")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("task2_runtime.png")
    plt.close()
    print("Saved task2_runtime.png")


if __name__ == "__main__":
    plot_results(run_benchmarks())
