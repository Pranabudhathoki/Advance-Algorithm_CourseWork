# Task 3 – Greedy Algorithm: Minimum Number of Platforms.

from __future__ import annotations


def min_platforms(arrivals: list[int], departures: list[int]) -> int:
    arrivals_sorted = sorted(arrivals)
    departures_sorted = sorted(departures)
    platforms = 0
    peak = 0
    arrival_idx = 0
    departure_idx = 0

    while arrival_idx < len(arrivals_sorted):
        if arrivals_sorted[arrival_idx] <= departures_sorted[departure_idx]:
            platforms += 1
            arrival_idx += 1
        else:
            platforms -= 1
            departure_idx += 1
        peak = max(peak, platforms)

    return peak

# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    # Train times represented in HHMM format as integers
    # e.g., 900 = 09:00 AM, 910 = 09:10 AM, 1200 = 12:00 PM
    train_arrivals = [900, 940, 950, 1100, 1500, 1800]
    train_departures = [910, 1200, 1120, 1130, 1900, 2000]

    print("=== Train Schedule ===")
    for arr, dep in zip(train_arrivals, train_departures):
        print(f"Arrival: {arr:04d} | Departure: {dep:04d}")

    required_platforms = min_platforms(train_arrivals, train_departures)

    print("-" * 35)
    print(f"Minimum Platforms Required: {required_platforms}")