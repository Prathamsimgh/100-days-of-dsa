from typing import List


def solve(board: List[List[str]]) -> None:
    """Flip every 'O' region that is fully surrounded by 'X' to 'X'.

    Any 'O' connected to the border (by 4-directional moves through 'O's)
    can never be surrounded, so mark all border-connected 'O's safe first,
    then flip every remaining 'O'. DFS from each border 'O' does the
    marking in place with a temporary 'S' label.
    Time O(m * n), space O(m * n) for the recursion stack in the worst case.
    """
    if not board or not board[0]:
        return
    rows, cols = len(board), len(board[0])

    def mark_safe(r: int, c: int) -> None:
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != "O":
            return
        board[r][c] = "S"
        mark_safe(r - 1, c)
        mark_safe(r + 1, c)
        mark_safe(r, c - 1)
        mark_safe(r, c + 1)

    for r in range(rows):
        mark_safe(r, 0)
        mark_safe(r, cols - 1)
    for c in range(cols):
        mark_safe(0, c)
        mark_safe(rows - 1, c)

    for r in range(rows):
        for c in range(cols):
            board[r][c] = "O" if board[r][c] == "S" else "X"


if __name__ == "__main__":
    board = [
        ["X", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "O", "X"],
        ["X", "O", "X", "X"],
    ]
    solve(board)
    assert board == [
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "O", "X", "X"],
    ]
    # all O's touch the border, nothing flips
    board = [["O", "O"], ["O", "O"]]
    solve(board)
    assert board == [["O", "O"], ["O", "O"]]
    # single cell O is on the border
    board = [["O"]]
    solve(board)
    assert board == [["O"]]
    # all X, nothing to do
    board = [["X", "X"], ["X", "X"]]
    solve(board)
    assert board == [["X", "X"], ["X", "X"]]
    # O ring on the border protects the inner X frame, centre flips
    board = [
        ["O", "O", "O"],
        ["O", "O", "O"],
        ["O", "O", "O"],
    ]
    solve(board)
    assert board == [
        ["O", "O", "O"],
        ["O", "O", "O"],
        ["O", "O", "O"],
    ]
    print("all cases passed")
