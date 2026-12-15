# Day 74 — Target Sum

**Topic:** Dynamic Programming (subset-sum / knapsack counting)

## Problem

Given an array `nums` of non-negative integers and an integer
`target`, assign a `+` or `-` sign to every number and count how many
assignments make the signed sum equal to `target`.

Example: `[1,1,1,1,1]`, target `3` → `5` (four pluses and one minus,
and the minus can sit in any of the five positions).

## Approach

Let `P` be the numbers given a `+` and `N` the numbers given a `-`.
Then `sum(P) - sum(N) = target` and `sum(P) + sum(N) = total`, which
gives `sum(P) = (total + target) / 2`. So instead of branching on
signs (2^n), count the subsets whose sum is that value — a 0/1
knapsack counting problem.

`dp[s]` holds the number of ways to reach subset sum `s` with the
numbers processed so far, starting from `dp[0] = 1` (the empty
subset). For each number, update `s` from high to low so the same
number cannot be taken twice in one round.

## Complexity

- Time: `O(n * need)` where `need = (total + target) / 2`.
- Space: `O(need)` — one rolling array.

## Edge cases

- `|target| > total`: unreachable, return `0`.
- `total + target` odd: `sum(P)` would not be an integer, return `0`.
- Zeroes in `nums`: each zero can take either sign, so it doubles the
  count — the DP handles this naturally since `dp[s] += dp[s - 0]`.
- Empty array: one way to reach `0` (assign nothing), none otherwise.
