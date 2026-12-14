# Day 73 — Minimum Path Sum

**Topic:** Dynamic Programming (2D grid)

## Problem

Given an `m x n` grid filled with non-negative numbers, find a path from
the top-left corner to the bottom-right corner, moving only **right** or
**down**, which minimises the sum of all numbers along the path.

Example: `[[1,3,1],[1,5,1],[4,2,1]]` → `7`, via `1 → 3 → 1 → 1 → 1`.

## Approach

The cheapest way to reach a cell is its own value plus the cheaper of
the cheapest ways to reach the cell above it and the cell to its left —
every valid path arrives from one of those two neighbours. The first
row is a running sum from the left and the first column a running sum
from above, since each has only one possible approach.

Only the previous row is needed to compute the next one, so the table
collapses to a single rolling array: scanning left to right, `dp[j]`
still holds the cost from above while `dp[j - 1]` has already been
updated for the current row, which is exactly the left neighbour.

## Complexity

- Time: `O(m * n)` — each cell is visited once.
- Space: `O(n)` — one row of the table.

## Edge cases

- `1 x 1` grid: the single cell is both start and target.
- Single row or single column: only one path exists, the full sum.
- Empty grid: no path, return `0`.
- A greedy "always take the smaller neighbour" walk fails: in
  `[[1,2,100],[3,4,100],[100,100,1]]` it gets trapped by the `100`s,
  while the DP still finds the true minimum.
