"""Day 77 - Non-overlapping Intervals (Greedy).

Given a collection of intervals, return the minimum number of
intervals to remove so the rest do not overlap. Intervals that only
touch at an endpoint, like [1, 2] and [2, 3], do not overlap.
"""


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    """Return the fewest removals that leave no overlaps.

    Sort by end time and keep an interval whenever it starts at or
    after the last kept interval ends. Keeping the interval that
    finishes earliest leaves the most room for everything after it,
    so this greedy choice never needs to be undone: any valid set can
    swap in the earliest-ending interval without losing a member.
    Removals are whatever was not kept.
    """
    if not intervals:
        return 0

    ordered = sorted(intervals, key=lambda iv: iv[1])
    kept = 1
    last_end = ordered[0][1]
    for start, end in ordered[1:]:
        if start >= last_end:
            kept += 1
            last_end = end
    return len(intervals) - kept


if __name__ == "__main__":
    assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert erase_overlap_intervals([[1, 2], [2, 3]]) == 0
    assert erase_overlap_intervals([]) == 0
    assert erase_overlap_intervals([[1, 10]]) == 0
    assert erase_overlap_intervals([[1, 100], [11, 22], [1, 11], [2, 12]]) == 2
    assert erase_overlap_intervals([[-5, -1], [-3, 0], [0, 2]]) == 1
    print("all tests passed")
