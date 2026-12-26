# Day 85 — N-Queens

**Topic:** Backtracking

## Problem

Place `n` queens on an `n x n` board so that no two queens attack
each other — no shared row, column, or diagonal — and return every
valid board. Each board is a list of strings, `'Q'` for a queen and
`'.'` for an empty square.

Example: `n = 4` → two boards, one of them
`[".Q..", "...Q", "Q...", "..Q."]`.

## Approach

Backtracking, one queen per row:

1. Fill rows top to bottom, exactly one queen per row, so row
   conflicts never need checking.
2. Keep three sets of attacked lines: used columns, used diagonals
   (`row - col` is constant along a diagonal), and used
   anti-diagonals (`row + col` is constant along the other). A
   square is safe only if none of its three keys is in the sets,
   which makes the safety check `O(1)` instead of rescanning the
   board.
3. Place a queen on a safe square, recurse to the next row, then
   undo the placement (remove from all three sets) before trying
   the next column.
4. Reaching row `n` means a full valid board: render it from the
   recorded column per row and save a copy.

## Complexity

- Time: `O(n!)` in the worst case — the search tries column
  permutations, but the diagonal sets prune most branches early, so
  the explored tree is far smaller in practice.
- Space: `O(n)` for the three sets, the placement list, and the
  recursion depth, excluding the output.

## Edge cases

- `n = 1` gives `[["Q"]]`; `n = 2` and `n = 3` have no solution
  and return `[]`.
- `n = 8` (the classic board) has 92 solutions.
- Forgetting to remove a key from a set while backtracking is the
  classic bug: lines stay marked as attacked and valid boards
  silently disappear.
- The board strings are built fresh at each solution, so later
  backtracking cannot mutate boards already saved.
