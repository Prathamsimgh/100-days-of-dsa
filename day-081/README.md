# Day 81 — Subsets

**Topic:** Backtracking

## Problem

Given an array of distinct integers, return all possible subsets
(the power set). The empty set and the full array both count, and
the order of the subsets does not matter.

Example: `nums = [1,2,3]` →
`[[], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3]]` (8 subsets).

## Approach

Each element is either in a subset or out of it, so the subsets are
exactly the nodes of a binary decision tree. Backtracking walks
that tree without ever revisiting an element:

1. Keep a `current` path and a `start` index — only elements from
   `start` onwards may still be added, which stops the same subset
   being built in two different orders.
2. On entering a call, record a copy of `current`: every partial
   path is already a complete subset.
3. For each remaining element, append it, recurse from the next
   index, then pop it back off to try the branch without it.

Because the input elements are distinct, no two paths produce the
same subset, so no deduplication is needed.

## Complexity

- Time: `O(n * 2^n)` — there are `2^n` subsets and copying each one
  costs up to `O(n)`.
- Space: `O(n)` extra for the recursion path, excluding the output.

## Edge cases

- Empty input: the only subset is `[]`, so the answer is `[[]]`.
- Single element `[0]` gives `[[], [0]]`.
- The result always has exactly `2^n` subsets, which is a quick
  sanity check for any input size.
- Recording `current` without copying it would alias every result
  to the same list — the copy on entry is essential.
