"""Day 87 - Single Number (Bit Manipulation).

Given a non-empty array where every element appears twice except for
one, find that single element. For [4, 1, 2, 1, 2] the answer is 4.
"""


def single_number(nums: list[int]) -> int:
    """Return the element that appears once; all others appear twice.

    XOR is its own inverse: x ^ x == 0 and x ^ 0 == x, and it is
    commutative, so folding XOR over the whole array cancels every
    paired value and leaves only the unpaired one. That gives linear
    time with constant extra space, unlike a hash set.
    """
    result = 0
    for num in nums:
        result ^= num
    return result


if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1
    assert single_number([-1, -1, -2]) == -2
    assert single_number([0, 0, 7]) == 7
    print("all tests passed")
