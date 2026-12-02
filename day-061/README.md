# Day 61 — Surrounded Regions

**Topic:** Graphs

## Problem

Given an `m x n` board of `'X'` and `'O'`, capture every region of `'O'`s
that is completely surrounded by `'X'` — flip those `'O'`s to `'X'`. A
region is surrounded when no `'O'` in it touches the board's border.
Modify the board in place.

## Approach

Work backwards from the border: any `'O'` connected to the border
(4-directionally, through other `'O'`s) can never be surrounded. Run DFS
from every border `'O'`, marking each reachable `'O'` as safe with a
temporary `'S'` label. Afterwards, every remaining `'O'` is surrounded
and gets flipped to `'X'`, while `'S'` cells are restored to `'O'`.

The key insight is that it is cheaper to find the few unsurrounded
regions from the border than to test every interior region for a path
to the border.

## Complexity

- Time: O(m * n)
- Space: O(m * n) for the recursion stack in the worst case (all `'O'`s)

## Edge cases

- Empty board or empty rows — nothing to do.
- Every `'O'` touches the border — nothing flips.
- Single cell `'O'` — it is on the border, stays `'O'`.
- All `'X'` board — nothing to do.
