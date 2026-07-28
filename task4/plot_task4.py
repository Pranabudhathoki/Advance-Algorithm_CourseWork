"""Task 4 – Plot solution quality and runtime comparisons."""

from __future__ import annotations

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

from benchmark_task4 import run_benchmarks


def plot_results(results: dict[int, dict[str, float | int]]) -> None:
    if plt is None:
        print("matplotlib is not installed; run: pip install matplotlib")
        return

    sizes = sorted(results.keys())

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, [results[s]["greedy_bins"] for s in sizes], marker="o", label="Greedy FFD")
    plt.plot(sizes, [results[s]["sa_bins"] for s in sizes], marker="o", label="Simulated Annealing")
    plt.xlabel("Number of items (n)")
    plt.ylabel("Bins used")
    plt.title("Solution quality comparison")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("task4_quality.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, [results[s]["greedy_time"] for s in sizes], marker="o", label="Greedy FFD")
    plt.plot(sizes, [results[s]["sa_time"] for s in sizes], marker="o", label="Simulated Annealing")
    plt.xlabel("Number of items (n)")
    plt.ylabel("Time (seconds)")
    plt.title("Runtime comparison")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("task4_runtime.png")
    plt.close()
    print("Saved task4_quality.png, task4_runtime.png")


if __name__ == "__main__":
    plot_results(run_benchmarks())
