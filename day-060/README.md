# Day 60 — Cheapest Flights Within K Stops

**Topic:** Graphs

## Problem

There are `n` cities and flights given as `[from, to, price]`. Find the
cheapest price to travel from `src` to `dst` using at most `k` stops
(i.e. at most `k + 1` flights). Return `-1` if no such route exists.

## Approach

Bellman-Ford limited to `k + 1` rounds. Each round relaxes every flight
once, using only the prices computed in the previous round, so a route
gains at most one extra flight per round — a route found in round `i`
uses exactly `i` flights. Copying the price array before each round is
essential: relaxing in place would let one round chain several flights
together and break the stop limit.

Plain Dijkstra doesn't work here: the cheapest route to a city may use
more stops than a pricier one, and Dijkstra's greedy choice discards
the pricier-but-shorter route.

## Complexity

- Time: O(k * E)
- Space: O(n)

## Edge cases

- `k = 0` — only a direct flight counts.
- `dst` unreachable within the stop limit — return `-1` even if a
  longer route exists.
- A cheaper route that needs more than `k` stops must not be picked.
