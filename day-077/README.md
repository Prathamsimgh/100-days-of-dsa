# Day 77 — Non-overlapping Intervals

**Topic:** Greedy

## Problem

Given an array of intervals where `intervals[i] = [start, end]`, return
the minimum number of intervals to remove so that the remaining
intervals do not overlap. Intervals that only touch at an endpoint,
like `[1,2]` and `[2,3]`, do not overlap.

Example: `[[1,2],[2,3],[3,4],[1,3]]` → `1` (remove `[1,3]`).
`[[1,2],[1,2],[1,2]]` → `2`. `[[1,2],[2,3]]` → `0`.

## Approach

Sort by end time, then keep an interval whenever it starts at or after
the last kept interval ends:

1. The interval that finishes earliest leaves the most room for
   everything after it, so keeping it is never a mistake — any valid
   set can swap it in for its own first interval without shrinking.
2. Scanning in end order, an interval that starts before the last
   kept end overlaps and is skipped; one that starts at or after it
   is kept and becomes the new boundary.
3. The answer is the total count minus the number kept.

This is the classic activity-selection argument: earliest finish
first maximises how many intervals fit.

## Complexity

- Time: `O(n log n)` — dominated by the sort; the scan is linear.
- Space: `O(n)` for the sorted copy (`O(1)` extra if sorted in place).

## Edge cases

- Empty input: nothing to remove, return `0`.
- A single interval never overlaps anything.
- Touching endpoints (`[1,2]`, `[2,3]`) are kept, not removed.
- Duplicates all overlap each other, so all but one are removed.
- Negative coordinates work the same; only comparisons matter.
