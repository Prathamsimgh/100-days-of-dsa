"""Day 74 - Target Sum (Dynamic Programming).

Given an array of non-negative integers and a target, count the ways
to assign a '+' or '-' sign to each number so the signed sum equals
the target.
"""


def find_target_sum_ways(nums: list[int], target: int) -> int:
    """Return the number of sign assignments reaching ``target``.

    Split the numbers into a positive group P and a negative group N.
    Then sum(P) - sum(N) = target and sum(P) + sum(N) = total, so
    sum(P) = (total + target) / 2. Counting sign assignments is now
    counting subsets with that sum - a 0/1 knapsack counting problem.
    dp[s] is the number of ways to reach subset sum s using the
    numbers seen so far; iterating s downwards keeps each number
    usable at most once.
    """
    total = sum(nums)
    if abs(target) > total or (total + target) % 2 != 0:
        return 0
    need = (total + target) // 2
    dp = [0] * (need + 1)
    dp[0] = 1
    for num in nums:
        for s in range(need, num - 1, -1):
            dp[s] += dp[s - num]
    return dp[need]


if __name__ == "__main__":
    assert find_target_sum_ways([1, 1, 1, 1, 1], 3) == 5
    assert find_target_sum_ways([1], 1) == 1
    assert find_target_sum_ways([1], 2) == 0
    assert find_target_sum_ways([2, 2, 2], 2) == 3
    assert find_target_sum_ways([0, 0, 1], 1) == 4
    assert find_target_sum_ways([], 0) == 1
    assert find_target_sum_ways([], 1) == 0
    assert find_target_sum_ways([1, 2, 3], 0) == 2
    print("all tests passed")
