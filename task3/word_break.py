# Task 3 – Dynamic Programming: Word Break Problem.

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


# --- Driver Code (Execution Section) ---
if __name__ == "__main__":
    dictionary = {"apple", "pen", "applepen", "pine", "pineapple"}

    # Test Case 1: Multiple valid segmentations
    target_string1 = "pineappleapplepen"
    is_valid1, num_ways1 = word_break(target_string1, dictionary)

    print(f"Target String: '{target_string1}'")
    print(f"Can Segment? {is_valid1}")
    print(f"Total Unique Ways: {num_ways1}")

    print("-" * 40)

    # Test Case 2: Invalid segmentation
    target_string2 = "catsandog"
    invalid_dict = {"cats", "dog", "sand", "and", "cat"}
    is_valid2, num_ways2 = word_break(target_string2, invalid_dict)

    print(f"Target String: '{target_string2}'")
    print(f"Can Segment? {is_valid2}")
    print(f"Total Unique Ways: {num_ways2}")