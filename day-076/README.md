# Day 76 — Gas Station

**Topic:** Greedy

## Problem

There are `n` gas stations on a circular route. `gas[i]` is the fuel
available at station `i`, and `cost[i]` is the fuel needed to drive
from station `i` to station `i + 1` (wrapping around). The tank starts
empty with unlimited capacity. Return the starting station index that
lets the car complete the full circuit, or `-1` if it is impossible.
If a solution exists, it is guaranteed to be unique.

Example: `gas = [1,2,3,4,5]`, `cost = [3,4,5,1,2]` → `3` (start at
station 3, collect 4 + 5 fuel, and the surplus carries through the
expensive early legs). `gas = [2,3,4]`, `cost = [3,4,3]` → `-1`
(total gas 9 < total cost 10).

## Approach

Two observations make one pass enough:

1. If `sum(gas) < sum(cost)`, the circuit is impossible from any
   start, so return `-1` immediately. Otherwise a valid start exists.
2. Track a candidate `start` and the running `tank` since that start.
   If the tank goes negative at station `i`, the candidate fails —
   and so does every station between `start` and `i`, because each of
   them would have arrived at `i` with at most as much fuel as the
   candidate had. So the next candidate is `i + 1` with an empty tank.

When the scan finishes, the surviving candidate is the unique answer:
the total surplus guarantees the wrap-around legs are covered.

## Complexity

- Time: `O(n)` — one pass over the stations (plus the two sums).
- Space: `O(1)` — a candidate index and a running tank.

## Edge cases

- Total gas below total cost: impossible, return `-1` without scanning.
- Single station: answer is `0` if `gas[0] >= cost[0]`, else `-1`.
- Every leg exactly breaks even: station `0` works, tank never negative.
- A station with zero gas is fine as long as the surplus covers its leg.
