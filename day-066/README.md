# Coin Change

## Problem

Given an integer array `coins` of coin denominations and an integer
`amount`, return the fewest number of coins needed to make up that
amount. If the amount cannot be made up by any combination of the
coins, return `-1`. You may use an unlimited number of each coin.

For example, `coins = [1, 2, 5]`, `amount = 11` needs 3 coins
(`5 + 5 + 1`).

## Approach

Let `dp[x]` be the minimum number of coins that sum to `x`. The empty
amount needs zero coins, so `dp[0] = 0`. For every amount `x` from 1
to `amount`, try each coin `c <= x`: using that coin once leaves the
smaller amount `x - c`, whose best answer is `dp[x - c]`, so the
candidate for `dp[x]` is `dp[x - c] + 1`. Take the minimum over all
coins. Amounts that stay unreachable keep a sentinel value
(`amount + 1`, more than any real answer) and are reported as `-1`.

## Complexity

- Time: O(amount · k) — for each of the `amount` values we try all `k` coins.
- Space: O(amount) — the dp array.

## Edge cases

- Amount `0`: zero coins needed, answer is `0`.
- No combination reaches the amount (e.g. `coins = [2]`, `amount = 3`):
  answer is `-1`.
- Empty coin list with a positive amount: impossible, answer `-1`.
- A single coin of value 1 can make any amount; the answer then equals
  the amount itself.
