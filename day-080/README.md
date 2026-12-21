# Day 80 — Candy

**Topic:** Greedy

## Problem

There are `n` children in a line, each with a rating. Give out candies
so that every child gets at least one, and any child rated higher than
a neighbour gets more candies than that neighbour. Return the minimum
total number of candies needed.

Example: `ratings = [1,0,2]` → `5`, with distribution `[2,1,2]`.

## Approach

The two neighbour rules point in opposite directions, so handle one
direction at a time:

1. Left to right: start everyone at 1; a child rated higher than the
   left neighbour gets one more than that neighbour.
2. Right to left: a child rated higher than the right neighbour must
   have at least one more than that neighbour — raise the count if
   needed, never lower it, so the left-to-right rule stays intact.

After both passes every rising run is strictly increasing in candies,
and each count equals the length of the longest rising run ending
there, which is exactly what the rules force. Nothing can be shaved
off, so the total is minimal.

## Complexity

- Time: `O(n)` — two linear passes.
- Space: `O(n)` — one candy count per child.

## Edge cases

- Single child: `1` candy.
- Equal neighbours owe each other nothing, so `[2,2,2]` costs `3`.
- Strictly rising or falling ratings form one long run:
  `[1,2,3,4]` and `[4,3,2,1]` both cost `1+2+3+4 = 10`.
- A peak between two slopes (e.g. `[1,3,2]`) is set by the taller
  side; the `max` in the second pass is what handles this.
