# Day 75 — Jump Game

**Topic:** Greedy

## Problem

Given an array `nums` where `nums[i]` is the maximum jump length from
index `i`, return `True` if the last index can be reached starting
from index `0`, otherwise `False`.

Example: `[2,3,1,1,4]` → `True` (jump 1 step to index 1, then 3 steps
to the end). `[3,2,1,0,4]` → `False` (every path lands on index 3,
where the jump length is 0).

## Approach

One greedy pass tracking `farthest`, the furthest index reachable so
far. At index `i`, if `i > farthest` the scan has hit a gap that no
earlier jump could cross, so the end is unreachable. Otherwise this
index is reachable, so extend the reach to `max(farthest, i + nums[i])`.
As soon as the reach covers the last index, return `True` early.

This works because reachability is monotone: if an index is within
`farthest`, some chain of jumps lands on or before it, and every
index up to `farthest` is reachable — there is never a reason to
prefer a shorter jump.

## Complexity

- Time: `O(n)` — single pass, often shorter with the early exit.
- Space: `O(1)` — one running maximum.

## Edge cases

- Single element `[0]`: already at the last index, return `True`.
- Zero at the start with more elements after it: stuck, `False`.
- A zero in the middle is fine as long as an earlier jump clears it.
- Large first jump that overshoots the end: early exit, `True`.
