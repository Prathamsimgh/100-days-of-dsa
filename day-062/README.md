# Day 62 — Number of Provinces

**Topic:** Graphs

## Problem

There are `n` cities. `is_connected[i][j] == 1` means city `i` and city `j`
are directly connected. A province is a group of cities that are directly
or indirectly connected. Return the total number of provinces.

## Approach

This is counting connected components in an undirected graph, and the
adjacency matrix makes union-find the natural fit. Start with each city
in its own set. Scan the upper triangle of the matrix and union every
pair of directly connected cities. After all unions, the number of
distinct set roots is the number of provinces.

Union-find keeps this near-linear: path compression flattens the trees
on every `find`, and union by rank keeps them shallow, so each union
costs effectively constant time.

## Complexity

- Time: O(n^2 * alpha(n)) — the n^2 matrix scan dominates
- Space: O(n) for the parent and rank arrays

## Edge cases

- Single city — one province.
- No connections at all — `n` provinces.
- Fully connected matrix — one province.
- Indirect connection only (A–B, B–C, no A–C) — still one province.
