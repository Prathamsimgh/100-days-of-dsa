# Day 88 — Missing Number

**Topic:** Bit Manipulation

## Problem

Given an array `nums` of `n` distinct numbers taken from the
range `[0, n]`, find the one number in that range that is
missing from the array.

Example: `[3, 0, 1]` → `2`.

## Approach

XOR the indices against the values:

1. Start with `result = n`, covering the top of the range.
2. For each position, fold in `index ^ nums[index]`.
3. Every present value appears twice — once as an index and
   once as an element — so it cancels itself out
   (`x ^ x == 0`). The missing value appears only as an index,
   so it is the only thing left in `result`.

The alternative is the arithmetic series `n * (n + 1) / 2`
minus the array sum, which works here but can overflow in
fixed-width languages; the XOR version never grows.

## Complexity

- Time: `O(n)` — one pass over the array.
- Space: `O(1)` — a single accumulator.

## Edge cases

- Missing value is `n` itself: `[0, 1]` → `2`.
- Missing value is `0`: `[1]` → `0`.
- Single element: `[0]` → `1`.
- Order does not matter, since XOR is commutative:
  `[9, 6, 4, 2, 3, 5, 7, 0, 1]` → `8`.
