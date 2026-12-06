# Longest Increasing Subsequence

## Problem

Given an integer array `nums`, return the length of the longest
strictly increasing subsequence. A subsequence keeps the relative
order of the original array but need not be contiguous — for example,
`[2, 5, 7, 101]` is an increasing subsequence of
`[10, 9, 2, 5, 3, 7, 101, 18]`, with length 4.

## Approach

Let `dp[i]` be the length of the longest increasing subsequence that
ends exactly at index `i`. For each `i`, scan every earlier index
`j < i`: if `nums[j] < nums[i]`, the subsequence ending at `j` can be
extended with `nums[i]`, giving a candidate length of `dp[j] + 1`.
Take the best of those candidates (or 1, the subsequence made of
`nums[i]` alone). The answer is the maximum over all `dp[i]`.

## Complexity

- Time: O(n^2) — for each of the n positions we scan all earlier ones.
- Space: O(n) — the dp array.

## Edge cases

- Empty array (`[]`): no subsequence exists, answer is `0`.
- A single element: the subsequence is the element itself, length `1`.
- All elements equal (`[7, 7, 7, ...]`): the subsequence must be
  strictly increasing, so no element can follow another — length `1`.
- Strictly decreasing input: every subsequence has length `1`.
- Strictly increasing input: the whole array is the answer, length `n`.
