"""Day 88 - Missing Number (Bit Manipulation).

Given an array of n distinct numbers taken from the range [0, n],
find the one number in that range missing from the array. For
[3, 0, 1] the answer is 2.
"""


def missing_number(nums: list[int]) -> int:
    """Return the missing value from [0, len(nums)].

    XOR every index 0..n together with every value in the array.
    Each present value appears twice -- once as an index, once as
    an element -- so it cancels out (x ^ x == 0). The missing
    value appears only as an index, so it is what remains. This
    avoids both a hash set and the overflow risk of the
    arithmetic-series sum in fixed-width languages.
    """
    result = len(nums)
    for index, num in enumerate(nums):
        result ^= index ^ num
    return result


if __name__ == "__main__":
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert missing_number([0]) == 1
    assert missing_number([1]) == 0
    assert missing_number([0, 2, 3, 4]) == 1
    print("all tests passed")
