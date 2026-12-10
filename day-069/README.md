# Day 69 — Decode Ways

**Topic:** Dynamic Programming

## Problem

A message containing letters `A`–`Z` is encoded as numbers: `A = 1`, `B = 2`,
..., `Z = 26`. Given a string `s` of digits, return the number of ways to
decode it back to letters. A `0` can never stand alone — it only appears as
part of `10` or `20`.

## Approach

One-dimensional DP over the string. Let `dp[i]` be the number of ways to
decode the first `i` characters. For the character at position `i`:

- Take it alone if it isn't `'0'` — add `dp[i-1]`.
- Take the last two digits together if they form a number from 10 to 26 —
  add `dp[i-2]`.

Only the previous two values are needed, so the table collapses to two
variables. A string starting with `'0'` has no decodings, and if neither
choice is valid at some position the answer is 0 immediately.

## Complexity

- Time: O(n)
- Space: O(1)

## Edge cases

- Leading `'0'` (`"06"`) — 0 ways; the mapping has no letter for 0 alone.
- `"10"` and `"20"` — exactly 1 way each; the 0 must pair with the digit
  before it.
- `"27"` — only 1 way; 27 is past Z, so the pair option is off the table.
- A run like `"11106"` — the `'0'` forces a pair (`10`), giving 2 ways.
