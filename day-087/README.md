# Day 87 — Single Number

**Topic:** Bit Manipulation

## Problem

Given a non-empty array of integers where every element appears
twice except for one, find that single element.

Example: `[4, 1, 2, 1, 2]` → `4`.

## Approach

Fold XOR over the whole array:

1. Start with `result = 0`.
2. XOR each element into `result`.
3. XOR is its own inverse (`x ^ x == 0`, `x ^ 0 == x`) and is
   commutative, so every paired value cancels itself out
   regardless of order, and only the unpaired element remains.

This avoids the hash-set approach and its extra memory.

## Complexity

- Time: `O(n)` — one pass over the array.
- Space: `O(1)` — a single accumulator.

## Edge cases

- A single-element array returns that element (`[1]` → `1`).
- Negative values work unchanged: `[-1, -1, -2]` → `-2`, since
  XOR operates on the two's-complement bit pattern.
- Zero pairs cancel like any other value: `[0, 0, 7]` → `7`.
- The guarantee that exactly one element is unpaired is what
  makes this work; with two unpaired elements the result would
  be their XOR, not either value.
