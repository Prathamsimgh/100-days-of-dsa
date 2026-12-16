"""Day 75 - Jump Game (Greedy).

Given an array where nums[i] is the maximum jump length from index i,
return True if the last index can be reached starting from index 0.
"""


def can_jump(nums: list[int]) -> bool:
    """Return whether the last index is reachable from index 0.

    Greedy scan keeping the farthest index reachable so far. If the
    current index lies beyond that reach, there is a gap no jump can
    cross. Otherwise extend the reach with this index's jump length;
    reaching or passing the last index settles it early.
    """
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
        if farthest >= len(nums) - 1:
            return True
    return True


if __name__ == "__main__":
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    assert can_jump([0]) is True
    assert can_jump([1, 0, 1]) is False
    assert can_jump([2, 0, 0]) is True
    assert can_jump([1, 1, 1, 1]) is True
    assert can_jump([0, 1]) is False
    print("all tests passed")
