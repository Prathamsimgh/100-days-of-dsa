"""Day 72 - Unique Paths (Dynamic Programming).

A robot sits at the top-left corner of an m x n grid and can only move
right or down. Count the distinct paths to the bottom-right corner.
"""


def unique_paths(m: int, n: int) -> int:
    """Return the number of right/down paths through an m x n grid.

    dp[j] holds the number of ways to reach the current row at column j.
    Each cell inherits the ways from above (already in dp[j]) plus the
    ways from the left (dp[j - 1], already updated for this row), so one
    row of state is enough.
    """
    if m <= 0 or n <= 0:
        return 0
    dp = [1] * n  # first row: only one way along the top edge
    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]
    return dp[n - 1]


if __name__ == "__main__":
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3
    assert unique_paths(1, 1) == 1
    assert unique_paths(1, 10) == 1
    assert unique_paths(10, 1) == 1
    assert unique_paths(2, 2) == 2
    assert unique_paths(4, 4) == 20
    assert unique_paths(0, 5) == 0
    print("all tests passed")
