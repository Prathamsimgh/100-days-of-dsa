# Day 72 — Unique Paths

**Topic:** Dynamic Programming (2D grid)

## Problem

A robot is located at the top-left corner of an `m x n` grid. It can only
move **right** or **down** at any point. How many distinct paths are there
to reach the bottom-right corner?

Example: `m = 3, n = 7` → `28`. `m = 3, n = 2` → `3`
(right/down/down, down/right/down, down/down/right).

## Approach

The number of ways to reach a cell is the ways to reach the cell above it
plus the ways to reach the cell to its left — every path arrives from one
of those two neighbours. The first row and first column are all `1`s,
since there is exactly one straight-line route along each edge.

Only the previous row is needed to compute the next one, so the table
collapses to a single rolling array: scanning left to right, `dp[j]`
still holds the value from above while `dp[j - 1]` has already been
updated for the current row, which is exactly the left neighbour.

## Complexity

- Time: `O(m * n)` — each cell is visited once.
- Space: `O(n)` — one row of the table.

## Edge cases

- `1 x 1` grid: already at the target, one (empty) path.
- Single row or single column: exactly one path.
- `m` or `n` equal to `0`: no grid, zero paths.
- The answer also equals the binomial coefficient `C(m + n - 2, m - 1)`
  (choose which of the total moves are the down moves), a handy check:
  `C(8, 2) = 28` for the `3 x 7` case.
