"""Day 84 - Word Search (Backtracking).

Given a grid of letters and a word, return True if the word can be
formed by a path of horizontally or vertically adjacent cells.
Each cell may be used at most once in the path. For example the
grid below contains "ABCCED" and "SEE" but not "ABCB".
"""


def exist(board: list[list[str]], word: str) -> bool:
    """Return True if word can be traced on board without reusing cells.

    Try every cell matching the first letter as a starting point,
    then backtrack: mark the cell visited before recursing into its
    four neighbours and unmark it on the way out, so other paths can
    still use it. The visited mark is written into the board itself
    (a '#' placeholder) and restored afterwards, which keeps extra
    space down to the recursion depth.
    """
    if not board or not board[0] or not word:
        return False
    rows, cols = len(board), len(board[0])

    def backtrack(r: int, c: int, index: int) -> bool:
        if index == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return False
        if board[r][c] != word[index]:
            return False
        saved = board[r][c]
        board[r][c] = "#"
        found = (
            backtrack(r + 1, c, index + 1)
            or backtrack(r - 1, c, index + 1)
            or backtrack(r, c + 1, index + 1)
            or backtrack(r, c - 1, index + 1)
        )
        board[r][c] = saved
        return found

    return any(
        backtrack(r, c, 0)
        for r in range(rows)
        for c in range(cols)
        if board[r][c] == word[0]
    )


if __name__ == "__main__":
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert exist([row[:] for row in board], "ABCCED") is True
    assert exist([row[:] for row in board], "SEE") is True
    assert exist([row[:] for row in board], "ABCB") is False
    assert exist([["A"]], "A") is True
    assert exist([["A"]], "B") is False
    assert exist([["A", "A"]], "AAA") is False
    # board is restored after the search
    probe = [row[:] for row in board]
    exist(probe, "ABCCED")
    assert probe == board
    print("all tests passed")
