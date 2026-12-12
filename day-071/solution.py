def can_partition(nums: list[int]) -> bool:
    """Return True if nums can be split into two subsets of equal sum.

    If the total is odd the split is impossible. Otherwise the question
    becomes a 0/1 knapsack: can some subset sum to exactly total // 2?
    dp[s] says whether sum s is reachable with the numbers seen so far.
    Each number updates the table from high to low, so it is used at
    most once; going low to high would let the same number be picked
    again and again.

    Time O(n * target), space O(target) for the single row.
    """
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2

    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for s in range(target, num - 1, -1):
            dp[s] = dp[s] or dp[s - num]
        if dp[target]:
            return True
    return dp[target]


if __name__ == "__main__":
    assert can_partition([1, 5, 11, 5]) is True
    assert can_partition([1, 2, 3, 5]) is False
    assert can_partition([1, 1]) is True
    assert can_partition([2]) is False
    assert can_partition([1]) is False
    assert can_partition([3, 3, 3, 4, 5]) is True
    assert can_partition([1, 2, 5]) is False
    assert can_partition([100, 100]) is True
    print("all cases passed")
