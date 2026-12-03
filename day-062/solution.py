from typing import List


class UnionFind:
    """Disjoint-set union with path compression and union by rank."""

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1


def find_circle_num(is_connected: List[List[int]]) -> int:
    """Return the number of provinces (connected components).

    A province is a group of cities directly or indirectly connected.
    Union every pair (i, j) with is_connected[i][j] == 1, then count
    the distinct roots. O(n^2 * alpha(n)) time, O(n) space.
    """
    n = len(is_connected)
    uf = UnionFind(n)
    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j]:
                uf.union(i, j)
    return len({uf.find(i) for i in range(n)})


if __name__ == "__main__":
    assert find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
    assert find_circle_num([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3
    assert find_circle_num([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 1
    assert find_circle_num([[1]]) == 1
    assert find_circle_num(
        [[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 1], [1, 0, 1, 1]]
    ) == 1
    print("all cases passed")
