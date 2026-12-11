# Day 70 — Edit Distance

## Problem

Given two strings `word1` and `word2`, return the minimum number of
operations required to convert `word1` to `word2`. The allowed operations
are inserting a character, deleting a character, and replacing a character.

Example: `word1 = "horse"`, `word2 = "ros"` → `3`
(horse → rorse → rose → ros).

## Approach

Classic 2D DP where `dp[i][j]` is the edit distance between the first `i`
characters of `word1` and the first `j` characters of `word2`. The first
row and column are just the lengths, since converting to or from an empty
string costs one insert or delete per character. When the current
characters match, `dp[i][j] = dp[i-1][j-1]`; otherwise it is one plus the
cheapest of delete (`dp[i-1][j]`), insert (`dp[i][j-1]`) and replace
(`dp[i-1][j-1]`).

Only the previous row is ever read, so the table collapses to a single
rolling row updated in place. The one subtlety is saving the diagonal
value before it gets overwritten. Swapping the words so `word2` is the
shorter one keeps that row as small as possible.

## Complexity

- Time: O(m * n)
- Space: O(min(m, n))

## Edge cases

- Either string empty: the answer is the other string's length.
- Identical strings: 0, the diagonal carries straight through.
- Single differing character: one replace beats delete + insert.
