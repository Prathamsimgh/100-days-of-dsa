"""Day 83 - Combination Sum (Backtracking).

Given distinct positive integers and a target, return every unique
combination whose numbers sum to the target. The same number may be
used unlimited times. For example candidates [2, 3, 6, 7] with
target 7 gives [[2, 2, 3], [7]].
"""


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Return all combinations of candidates that sum to target.

    Sort first so the search can prune: once a candidate is larger
    than the remaining sum, every later candidate is too. The
    recursion carries a start index and passes the same index down
    (not start + 1), which is what allows reusing a number while
    still preventing the same combination in a different order.
    """
    result: list[list[int]] = []
    current: list[int] = []
    ordered = sorted(candidates)

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(current.copy())
            return
        for i in range(start, len(ordered)):
            value = ordered[i]
            if value > remaining:
                break
            current.append(value)
            backtrack(i, remaining - value)
            current.pop()

    backtrack(0, target)
    return result


if __name__ == "__main__":
    assert sorted(map(tuple, combination_sum([2, 3, 6, 7], 7))) == [(2, 2, 3), (7,)]
    assert sorted(map(tuple, combination_sum([2, 3, 5], 8))) == [
        (2, 2, 2, 2),
        (2, 3, 3),
        (3, 5),
    ]
    assert combination_sum([2], 1) == []
    assert combination_sum([7, 2, 3, 6], 7) == combination_sum([2, 3, 6, 7], 7)
    assert combination_sum([5], 5) == [[5]]
    print("all tests passed")
