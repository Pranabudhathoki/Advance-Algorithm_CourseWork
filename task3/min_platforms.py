"""Task 3 – Greedy Algorithm: Minimum Number of Platforms."""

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
