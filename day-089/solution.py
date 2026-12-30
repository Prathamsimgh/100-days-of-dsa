"""Day 89 - Counting Bits (Bit Manipulation).

Given an integer n, return an array ans of length n + 1 such that
for each i in [0, n], ans[i] is the number of set bits (1s) in
the binary representation of i. For n = 5 the answer is
[0, 1, 1, 2, 1, 2].
"""


def count_bits(n: int) -> list[int]:
    """Return the popcount of every integer from 0 to n.

    Dropping the lowest set bit of i gives a smaller number whose
    count is already known: ans[i] = ans[i & (i - 1)] + 1. The
    expression i & (i - 1) clears the rightmost 1 bit, so each
    entry reuses an earlier one instead of recounting from scratch.
    """
    ans = [0] * (n + 1)
    for i in range(1, n + 1):
        ans[i] = ans[i & (i - 1)] + 1
    return ans


if __name__ == "__main__":
    assert count_bits(0) == [0]
    assert count_bits(2) == [0, 1, 1]
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    assert count_bits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]
    assert count_bits(15)[-1] == 4
    assert count_bits(16)[-1] == 1
    print("all tests passed")
