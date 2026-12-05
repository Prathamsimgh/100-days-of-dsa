# House Robber

## Problem

You are a robber planning to rob houses along a street. Each house
`i` holds `nums[i]` money, but adjacent houses are connected to the
same security system — robbing two adjacent houses on the same night
triggers the alarm. Return the maximum amount of money you can rob
without alerting the police.

## Approach

At each house there are only two choices: skip it and keep the best
total so far, or rob it and add its money to the best total from two
houses back (the previous house is off-limits). Walk the street once,
keeping just those two running totals — the answer for the current
house is the max of the two choices, and the previous totals shift
forward by one.

## Complexity

- Time: O(n) — one pass over the houses.
- Space: O(1) — two variables.

## Edge cases

- Empty street (`[]`): nothing to rob, answer is `0`.
- A single house: rob it, answer is `nums[0]`.
- All houses equal (e.g. `[2, 1, 1, 2]`): the best pick is the two
  ends, `2 + 2 = 4` — skipping the middle pair beats robbing
  neighbours.
- A strictly increasing street: the optimum still skips every other
  house rather than taking the largest one alone.
