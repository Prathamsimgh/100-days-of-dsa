# Day 84 — Word Search

**Topic:** Backtracking

## Problem

Given a grid of letters and a word, return `True` if the word can be
formed by a path of horizontally or vertically adjacent cells.
Each cell may be used at most once in the path.

Example: on the grid `ABCE / SFCS / ADEE`, `ABCCED` and `SEE` exist,
but `ABCB` does not — it would need the same `B` twice.

## Approach

Backtracking from every possible start cell:

1. Try each cell matching the word's first letter as a start.
2. At each step, check bounds and that the cell matches the next
   letter; reaching the end of the word means success.
3. Mark the cell visited (overwrite with `#`) before recursing into
   the four neighbours, and restore it on the way out. The restore
   is the backtrack: it frees the cell for other paths while still
   preventing reuse within the current path.
4. Short-circuit with `or` so the search stops at the first full
   match instead of exploring every path.

## Complexity

- Time: `O(m * n * 3^L)` worst case for an `m × n` board and word
  length `L` — from each start cell, each step branches to at most
  3 new neighbours (the fourth is where we came from).
- Space: `O(L)` for the recursion depth; the visited marks live in
  the board itself, so no separate visited set is needed.

## Edge cases

- Single-cell board: matches only a one-letter word equal to it.
- A word longer than the number of cells can never match — the
  search just fails everywhere (e.g. `AAA` on a 1×2 board).
- The board is restored to its original contents after the call,
  including after a successful match, because every mark is undone
  before returning.
- Forgetting to restore the cell is the classic bug: later start
  positions then see `#` where a letter should be and miss matches.
