# Day 82 — Permutations

**Topic:** Backtracking

## Problem

Given an array of distinct integers, return all possible
permutations. The order of the permutations does not matter.

Example: `nums = [1,2,3]` →
`[[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1]]`
(6 permutations).

## Approach

A permutation is built one position at a time, and unlike subsets
the order of choices matters, so there is no `start` index —
instead a `used` flag tracks which elements are already placed:

1. Keep a `current` path and a `used` boolean per element.
2. If `current` is as long as the input, it is a complete
   permutation: record a copy and return.
3. Otherwise try every element that is not used yet: mark it,
   append it, recurse, then undo both changes before trying the
   next candidate for this position.

Because the input elements are distinct, no two paths produce the
same permutation, so no deduplication is needed.

## Complexity

- Time: `O(n * n!)` — there are `n!` permutations and copying each
  one costs `O(n)`.
- Space: `O(n)` extra for the recursion path and `used` flags,
  excluding the output.

## Edge cases

- Empty input: the only permutation is `[]`, so the answer is
  `[[]]`.
- Single element `[0]` gives `[[0]]`.
- The result always has exactly `n!` permutations, which is a quick
  sanity check for any input size.
- Forgetting to reset `used[i]` after recursing would silently drop
  every permutation that needs that element in a later position.
