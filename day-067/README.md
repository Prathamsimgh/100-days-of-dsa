# Day 67 — Longest Common Subsequence

**Topic:** Dynamic Programming

## Problem

Given two strings `text1` and `text2`, return the length of their longest
common subsequence. A subsequence keeps the relative order of characters
but need not be contiguous.

## Approach

Classic 2D DP. Let `dp[i][j]` be the LCS length of `text1[:i]` and
`text2[:j]`. When the current characters match, extend the diagonal cell
by one; otherwise carry forward the best of dropping one character from
either side:

- `dp[i][j] = dp[i-1][j-1] + 1` if `text1[i-1] == text2[j-1]`
- `dp[i][j] = max(dp[i-1][j], dp[i][j-1])` otherwise

The answer is `dp[m][n]`. The table can be squeezed to one row, but the
full table is kept here because it also lets you reconstruct the
subsequence itself by walking back from `dp[m][n]`.

## Complexity

- Time: O(m × n)
- Space: O(m × n)

## Edge cases

- Either string empty → LCS length 0.
- No common characters → 0 (e.g. `"abc"` vs `"def"`).
- Identical strings → the full length.
- Repeated characters: the recurrence handles them naturally, since a
  match only ever extends the diagonal cell once per position pair.
