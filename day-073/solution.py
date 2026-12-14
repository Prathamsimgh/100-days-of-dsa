"""Day 73 - Minimum Path Sum (Dynamic Programming).

Given an m x n grid of non-negative numbers, find a path from the
top-left to the bottom-right corner, moving only right or down, that
minimises the sum of the numbers along the path.
"""


def min_path_sum(grid: list[list[int]]) -> int:
    """Return the minimum right/down path sum through ``grid``.

    dp[j] holds the cheapest cost to reach the current row at column j.
    The cheapest way into a cell comes from above (dp[j], not yet
    updated for this row) or from the left (dp[j - 1], already
    updated), so one rolling row is enough. The first row can only be
    reached from the left, and the first column only from above.
    """
    if not grid or not grid[0]:
        return 0
    n = len(grid[0])
    dp = [0] * n
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            if i == 0 and j == 0:
                dp[j] = value
            elif i == 0:
                dp[j] = dp[j - 1] + value
            elif j == 0:
                dp[j] = dp[j] + value
            else:
                dp[j] = min(dp[j], dp[j - 1]) + value
    return dp[n - 1]


if __name__ == "__main__":
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    assert min_path_sum([[1]]) == 1
    assert min_path_sum([[1, 2, 3]]) == 6
    assert min_path_sum([[1], [2], [3]]) == 6
    assert min_path_sum([[1, 2], [1, 1]]) == 3
    assert min_path_sum([]) == 0
    print("all tests passed")
