# Day 58 — Pacific Atlantic Water Flow

**Topic:** Graphs

## Problem

Given an `m x n` grid of heights, the Pacific ocean touches the top
and left borders and the Atlantic ocean touches the bottom and right
borders. Water flows from a cell to a neighbouring cell of equal or
lower height. Find all cells from which water can flow to *both*
oceans.

## Approach

Checking every cell by flowing downhill to the oceans would repeat a
lot of work. Flip the direction: start from each ocean's border and
walk *uphill* — from a cell, move only to neighbours of equal or
greater height. Every cell reached from the Pacific border can drain
down to the Pacific, and likewise for the Atlantic. Run one DFS from
all Pacific-border cells and one from all Atlantic-border cells
(each border cell is a seed, so one DFS per ocean covers every
starting point), then intersect the two reachable sets. The border
cells themselves are trivially reachable from their own ocean.

## Complexity

- **Time:** O(m * n) — each cell is visited at most once per ocean.
- **Space:** O(m * n) — the two reachable sets plus recursion depth.

## Edge cases

- A single cell touches both oceans, so it is always in the answer.
- A flat grid: every cell can reach both oceans.
- A low valley surrounded by a high ridge can only reach one ocean
  (or neither, if the ridge blocks the downhill path).
- An empty grid has no cells to return.
