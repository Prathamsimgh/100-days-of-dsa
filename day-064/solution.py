from typing import List


def rob(nums: List[int]) -> int:
    """Return the most money that can be robbed without robbing two
    adjacent houses.

    At each house there are two choices: skip it and keep the best
    total so far, or rob it and add it to the best total from two
    houses back (the previous house is off-limits). Only the previous
    two totals matter, so the scan needs O(1) space.
    """
    prev_two = 0  # best total up to house i - 2
    prev_one = 0  # best total up to house i - 1
    for amount in nums:
        prev_two, prev_one = prev_one, max(prev_one, prev_two + amount)
    return prev_one


if __name__ == "__main__":
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    assert rob([]) == 0
    assert rob([5]) == 5
    assert rob([2, 1, 1, 2]) == 4
    print("all cases passed")
