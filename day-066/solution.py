from typing import List


def coin_change(coins: List[int], amount: int) -> int:
    """Return the fewest coins needed to make up `amount`, or -1 if impossible.

    Let dp[x] be the minimum number of coins that sum to x. For every
    amount from 1 to `amount`, try each coin c <= x and extend the best
    solution for x - c by one coin: dp[x] = 1 + min(dp[x - c]). dp[0] = 0
    (zero coins make amount zero); unreachable amounts stay at infinity
    and are reported as -1.
    """
    if amount < 0:
        return -1
    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x:
                dp[x] = min(dp[x], dp[x - c] + 1)
    return dp[amount] if dp[amount] != inf else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1], 1) == 1
    assert coin_change([1], 2) == 2
    assert coin_change([186, 419, 83, 408], 6249) == 20
    assert coin_change([2, 5, 10, 1], 27) == 4
    assert coin_change([], 5) == -1
    print("all cases passed")
