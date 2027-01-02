"""Day 92 - Sum of Two Integers (Bit Manipulation & Math).

Add two integers without using the + or - operators.
For example, 5 + 3 = 8 and -2 + 3 = 1.
"""

MASK = 0xFFFFFFFF
MAX_INT = 0x7FFFFFFF


def get_sum(a: int, b: int) -> int:
    """Return a + b using only bitwise operations.

    XOR adds bits without carry: 1 ^ 1 = 0, 1 ^ 0 = 1. The
    carry is where both bits are 1, i.e. (a & b) << 1. Repeat
    with (xor_result, carry) until there is no carry left.

    Python ints are unbounded, so negative numbers would keep
    generating carries forever. Masking to 32 bits each round
    simulates fixed-width two's complement, and a result with
    the sign bit set is converted back to a negative value.
    """
    a &= MASK
    b &= MASK
    while b:
        carry = ((a & b) << 1) & MASK
        a = (a ^ b) & MASK
        b = carry
    if a > MAX_INT:
        return a - (MASK + 1)
    return a


if __name__ == "__main__":
    assert get_sum(1, 2) == 3
    assert get_sum(5, 3) == 8
    assert get_sum(0, 0) == 0
    assert get_sum(-2, 3) == 1
    assert get_sum(-5, -3) == -8
    assert get_sum(7, -7) == 0
    assert get_sum(100, 200) == 300
    assert get_sum(-1000, 1) == -999
    print("all tests passed")
