# Day 89 — Counting Bits

**Topic:** Bit Manipulation

## Problem

Given an integer `n`, return an array `ans` of length `n + 1`
such that for each `i` in `[0, n]`, `ans[i]` is the number of
set bits (1s) in the binary representation of `i`.

Example: `n = 5` → `[0, 1, 1, 2, 1, 2]`.

## Approach

Reuse counts already computed instead of counting bits afresh
for every number:

1. `ans[0] = 0` — zero has no set bits.
2. For `i >= 1`, `i & (i - 1)` clears the rightmost set bit of
   `i`, giving a smaller number whose count is already in `ans`.
3. So `ans[i] = ans[i & (i - 1)] + 1` — the cleared bit plus the
   bits that remain.

An equivalent recurrence shifts right instead:
`ans[i] = ans[i >> 1] + (i & 1)`.

## Complexity

- Time: `O(n)` — one constant-time step per number.
- Space: `O(n)` — the output array itself; `O(1)` extra.

## Edge cases

- `n = 0`: `[0]`.
- Powers of two have exactly one set bit: `ans[16] == 1`.
- One below a power of two is all ones: `ans[15] == 4`.
- Consecutive runs double in length each time a new highest
  bit appears, which is why the counts repeat with a +1 shift.
