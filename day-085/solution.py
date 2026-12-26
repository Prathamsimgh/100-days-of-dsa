"""Day 85 - N-Queens (Backtracking).

Place n queens on an n x n board so that no two queens attack each
other, and return every valid board. Each board is a list of strings
where 'Q' marks a queen and '.' an empty square. For n = 4 there are
two solutions, e.g. [".Q..", "...Q", "Q...", "..Q."].
"""


def solve_n_queens(n: int) -> list[list[str]]:
    """Return all ways to place n non-attacking queens on an n x n board.

    Place one queen per row, top to bottom, so row conflicts are
    impossible by construction. Three sets track what is already
    under attack: used columns, used (row - col) diagonals, and used
    (row + col) anti-diagonals. A square is safe only if none of its
    three keys is in the sets, which makes the safety check O(1)
    instead of rescanning the board.
    """
    result: list[list[str]] = []
    columns: set[int] = set()
    diagonals: set[int] = set()  # row - col is constant on a diagonal
    anti_diagonals: set[int] = set()  # row + col is constant on the other
    placement: list[int] = []  # placement[row] = column of that row's queen

    def backtrack(row: int) -> None:
        if row == n:
            board = [
                "." * col + "Q" + "." * (n - col - 1) for col in placement
            ]
            result.append(board)
            return
        for col in range(n):
            if (
                col in columns
                or (row - col) in diagonals
                or (row + col) in anti_diagonals
            ):
                continue
            columns.add(col)
            diagonals.add(row - col)
            anti_diagonals.add(row + col)
            placement.append(col)
            backtrack(row + 1)
            placement.pop()
            columns.remove(col)
            diagonals.remove(row - col)
            anti_diagonals.remove(row + col)

    backtrack(0)
    return result


if __name__ == "__main__":
    assert solve_n_queens(1) == [["Q"]]
    assert solve_n_queens(2) == []
    assert solve_n_queens(3) == []
    assert sorted(solve_n_queens(4)) == sorted(
        [
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        ]
    )
    assert len(solve_n_queens(8)) == 92
    print("all tests passed")
