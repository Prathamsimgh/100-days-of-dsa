# Day 71 — Partition Equal Subset Sum

## Problem

Given an integer array `nums`, return `True` if the array can be
partitioned into two subsets such that the sum of the elements in both
subsets is equal, and `False` otherwise.

Example: `nums = [1, 5, 11, 5]` → `True` (`[1, 5, 5]` and `[11]`).

## Approach

If the total sum is odd, no equal split exists. Otherwise each subset
must sum to `target = total // 2`, so the problem reduces to a subset-sum
(0/1 knapsack) question: can some subset reach exactly `target`?

`dp[s]` records whether sum `s` is reachable using the numbers processed
so far, starting from `dp[0] = True`. For each number, the table is
updated from high sums down to low: `dp[s] = dp[s] or dp[s - num]`.
Scanning downwards matters — it guarantees each number is used at most
once, whereas scanning upwards would let the same number be reused
within its own pass. The search can stop as soon as `dp[target]` turns
true.

## Complexity

- Time: O(n * target), where target is half the total sum
- Space: O(target)

## Edge cases

- Odd total sum: immediately `False`.
- Single element: `False`, one side would have to be empty.
- Duplicate values are fine — each copy is a separate item.
- A value larger than `target` can never be part of the subset, so it
  simply never flips any `dp` entry.
