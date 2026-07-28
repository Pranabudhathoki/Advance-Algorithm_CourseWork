"""Task 3 – Dynamic Programming: Word Break Problem."""

from __future__ import annotations


def word_break(s: str, word_dict: set[str]) -> tuple[bool, int]:
    n = len(s)
    can_segment = [False] * (n + 1)
    ways = [0] * (n + 1)
    can_segment[0] = True
    ways[0] = 1

    for end in range(1, n + 1):
        for start in range(end):
            if can_segment[start] and s[start:end] in word_dict:
                can_segment[end] = True
                ways[end] += ways[start]

    return can_segment[n], ways[n]
