"""Day 81 - Subsets (Backtracking).

Given an array of distinct integers, return all possible subsets
(the power set). The empty set and the full array are both included,
and the order of the subsets does not matter. For example [1, 2, 3]
has 8 subsets: [], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3].
"""


def subsets(nums: list[int]) -> list[list[int]]:
    """Return every subset of nums using backtracking.

    Walk the array once, deciding for each element whether it joins
    the current subset or not. Every node of that decision tree is
    itself a valid subset, so record a copy of the current path on
    entry, then try extending it with each remaining element and
    undo the choice on the way back. Distinct inputs mean no
    duplicate subsets can be produced.
    """
    result: list[list[int]] = []
    current: list[int] = []

    def backtrack(start: int) -> None:
        result.append(current.copy())
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1)
            current.pop()

    backtrack(0)
    return result


if __name__ == "__main__":
    assert sorted(map(tuple, subsets([1, 2, 3]))) == sorted(
        map(tuple, [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    )
    assert len(subsets([1, 2, 3])) == 8
    assert subsets([]) == [[]]
    assert sorted(map(tuple, subsets([0]))) == [(), (0,)]
    assert len(subsets([1, 2, 3, 4])) == 16
    print("all tests passed")
