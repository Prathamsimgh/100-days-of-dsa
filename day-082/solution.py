"""Day 82 - Permutations (Backtracking).

Given an array of distinct integers, return all possible
permutations. The order of the permutations does not matter.
For example [1, 2, 3] has 6 permutations: [1, 2, 3], [1, 3, 2],
[2, 1, 3], [2, 3, 1], [3, 1, 2] and [3, 2, 1].
"""


def permute(nums: list[int]) -> list[list[int]]:
    """Return every permutation of nums using backtracking.

    Build the answer one position at a time. A used[] flag marks
    which elements are already in the current path, so each step
    only tries the elements that are still free. When the path is
    as long as the input it is a complete permutation: record a
    copy, then undo the last choice and try the next candidate.
    Distinct inputs mean no duplicate permutations are produced.
    """
    result: list[list[int]] = []
    current: list[int] = []
    used = [False] * len(nums)

    def backtrack() -> None:
        if len(current) == len(nums):
            result.append(current.copy())
            return
        for i, value in enumerate(nums):
            if used[i]:
                continue
            used[i] = True
            current.append(value)
            backtrack()
            current.pop()
            used[i] = False

    backtrack()
    return result


if __name__ == "__main__":
    assert sorted(map(tuple, permute([1, 2, 3]))) == sorted(
        map(
            tuple,
            [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]],
        )
    )
    assert len(permute([1, 2, 3])) == 6
    assert permute([]) == [[]]
    assert permute([0]) == [[0]]
    assert len(permute([1, 2, 3, 4])) == 24
    print("all tests passed")
