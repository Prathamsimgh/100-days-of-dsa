from typing import List, Set, Tuple


def pacific_atlantic(heights: List[List[int]]) -> List[List[int]]:
    """Return cells from which water can flow to both the Pacific and Atlantic.

    Water flows from a cell to a neighbouring cell of equal or lower
    height. Instead of checking every cell outwards, start from each
    ocean's border and walk *uphill* (to neighbours of equal or greater
    height) — every cell reached this way can drain down to that ocean.
    A cell reachable from both borders can flow to both oceans.
    """
    if not heights or not heights[0]:
        return []

    rows, cols = len(heights), len(heights[0])
    pacific: Set[Tuple[int, int]] = set()
    atlantic: Set[Tuple[int, int]] = set()

    def dfs(r: int, c: int, seen: Set[Tuple[int, int]]) -> None:
        seen.add((r, c))
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and (nr, nc) not in seen
                and heights[nr][nc] >= heights[r][c]
            ):
                dfs(nr, nc, seen)

    for r in range(rows):
        dfs(r, 0, pacific)
        dfs(r, cols - 1, atlantic)
    for c in range(cols):
        dfs(0, c, pacific)
        dfs(rows - 1, c, atlantic)

    return [list(cell) for cell in sorted(pacific & atlantic)]


if __name__ == "__main__":
    # Classic example from the problem statement
    assert pacific_atlantic(
        [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    ) == [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    # Single cell touches both oceans
    assert pacific_atlantic([[5]]) == [[0, 0]]
    # Flat grid — every cell can reach both oceans
    assert pacific_atlantic([[1, 1], [1, 1]]) == [[0, 0], [0, 1], [1, 0], [1, 1]]
    # A valley in the middle drains nowhere up the ridge to the Atlantic
    assert pacific_atlantic([[3, 3, 3], [3, 1, 3], [3, 3, 3]]) == [
        [0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]
    ]
    # Empty grid has no cells
    assert pacific_atlantic([]) == []
    print("all cases passed")
