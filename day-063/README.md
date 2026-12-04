# Climbing Stairs

## Problem

You are climbing a staircase with `n` steps. Each time you can climb
either 1 or 2 steps. In how many distinct ways can you climb to the
top?

## Approach

The number of ways to reach step `i` is the sum of the ways to reach
steps `i - 1` and `i - 2`, since the last move is a single step from
`i - 1` or a double step from `i - 2`. That is exactly the Fibonacci
recurrence, so the answer is the `(n + 1)`-th Fibonacci number. A
bottom-up pass keeping only the previous two counts is enough — no
array or recursion needed.

## Complexity

- Time: O(n) — one pass over the steps.
- Space: O(1) — two variables.

## Edge cases

- `n = 1`: one way (a single step).
- `n = 2`: two ways (1 + 1, or 2).
- Large `n` (e.g. 45): the count grows exponentially; Python's
  arbitrary-precision integers handle it directly.
