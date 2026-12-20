# Day 79 — Minimum Number of Arrows to Burst Balloons

**Topic:** Greedy

## Problem

Balloons hang on a wall as horizontal intervals `[x_start, x_end]`.
An arrow shot vertically at position `x` bursts every balloon with
`x_start <= x <= x_end`. Return the minimum number of arrows needed
to burst all balloons.

Example: `points = [[10,16],[2,8],[1,6],[7,12]]` → `2`. An arrow at
`x = 6` bursts `[2,8]` and `[1,6]`; an arrow at `x = 11` bursts
`[10,16]` and `[7,12]`.

## Approach

This is interval scheduling in disguise — the classic
earliest-finish-first greedy:

1. Sort balloons by right endpoint.
2. Shoot at the right edge of the earliest-finishing balloon. That
   shot bursts it plus every balloon overlapping that point.
3. Skip all balloons already burst; when a balloon starts strictly
   after the last shot, fire a new arrow at its right edge.

Shooting at the earliest right edge is never worse than any other
choice for that balloon: any valid solution must place a shot inside
it, and moving that shot right to its edge can only keep or gain
overlaps with the balloons that remain.

## Complexity

- Time: `O(n log n)` — dominated by the sort; the scan is linear.
- Space: `O(n)` — sorted copy of the intervals (`O(1)` extra if
  sorting in place is acceptable).

## Edge cases

- No balloons: `0` arrows.
- Balloons touching at an endpoint (`[1,2]`, `[2,3]`): one arrow at
  `x = 2` bursts both, so the next shot is needed only when
  `start > shot_x`, not `>=`.
- Nested intervals: the innermost balloon's right edge decides the
  shot, which still lies inside every enclosing balloon.
- Negative coordinates work unchanged; only comparisons matter.
