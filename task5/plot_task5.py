"""Task 5 – Plot observed vs ideal speedup."""

from __future__ import annotations

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

from benchmark_task5 import THREAD_COUNTS, run_benchmarks


def plot_results(results: dict[int, float]) -> None:
    if plt is None:
        print("matplotlib is not installed; run: pip install matplotlib")
        return

    baseline = results[1]
    observed = [baseline / results[t] if results[t] > 0 else 0 for t in THREAD_COUNTS]
    ideal = THREAD_COUNTS

    plt.figure(figsize=(8, 5))
    plt.plot(THREAD_COUNTS, ideal, marker="o", label="Ideal speedup")
    plt.plot(THREAD_COUNTS, observed, marker="o", label="Observed speedup")
    plt.xlabel("Thread count")
    plt.ylabel("Speedup")
    plt.title("Observed vs ideal speedup")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("task5_speedup.png")
    plt.close()
    print("Saved task5_speedup.png")


if __name__ == "__main__":
    plot_results(run_benchmarks())
