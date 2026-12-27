# Day 86 — Generate Parentheses

**Topic:** Backtracking

## Problem

Given `n` pairs of parentheses, return every combination of
well-formed parentheses.

Example: `n = 3` →
`["((()))", "(()())", "(())()", "()(())", "()()()"]`.

## Approach

Backtracking with prefix pruning:

1. Build the string one character at a time, tracking how many
   `(` and `)` have been placed so far.
2. Add `(` only while fewer than `n` openings are used.
3. Add `)` only while it would not outnumber the openings placed
   so far. That condition is exactly what keeps every prefix of
   the string valid, so no invalid string is ever built and then
   filtered out.
4. At length `2n` the string is complete and well-formed by
   construction: record a copy, then undo the last character and
   try the other branch.

Trying `(` before `)` yields the combinations in lexicographic
order.

## Complexity

- Time: `O(Cn * n)` where `Cn` is the nth Catalan number — there
  are `Cn` valid strings and each costs `O(n)` to build and copy.
- Space: `O(n)` for the current string and the recursion depth,
  excluding the output.

## Edge cases

- `n = 0` returns `[""]` — one empty combination, matching the
  Catalan base case.
- `n = 1` returns `["()"]`; `n = 2` returns `["(())", "()()"]`.
- The counts for `n = 0..5` are `1, 1, 2, 5, 14, 42` (Catalan
  numbers), a quick sanity check on the pruning rules.
- Allowing `)` when `closed == opened` is the classic bug: it
  produces prefixes like `())` that can never be repaired.
