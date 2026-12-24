# Day 83 — Combination Sum

**Topic:** Backtracking

## Problem

Given distinct positive integers and a target, return every unique
combination whose numbers sum to the target. The same number may be
used unlimited times, and combinations that differ only in order
count as one.

Example: `candidates = [2,3,6,7], target = 7` → `[[2,2,3], [7]]`.

## Approach

Backtracking with a `start` index, plus sorting for pruning:

1. Sort the candidates first.
2. Track the current combination and how much of the target is
   still remaining. Remaining `0` means a valid combination:
   record a copy and return.
3. Try candidates from `start` onwards. If a candidate exceeds the
   remaining sum, break — sorting means all later ones do too.
4. Recurse with the **same** index `i`, not `i + 1`: that is what
   allows unlimited reuse of a number. The `start` index still
   stops the same set being rebuilt in a different order, so no
   deduplication pass is needed.

## Complexity

- Time: exponential in the worst case — bounded by the number of
  combinations explored, roughly `O(n^(target / min))` before
  pruning; sorting keeps the explored tree much smaller in
  practice.
- Space: `O(target / min)` for the recursion depth, excluding the
  output.

## Edge cases

- No combination reaches the target (e.g. `[2]`, target `1`):
  returns `[]`.
- Unsorted input gives the same answer as sorted input, since the
  function sorts internally.
- A single candidate equal to the target gives `[[target]]`.
- Passing `i + 1` instead of `i` would silently turn this into
  Combination Sum II (each number once) and drop answers like
  `[2,2,3]`.
