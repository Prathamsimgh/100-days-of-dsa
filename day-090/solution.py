"""Day 90 - Reverse Bits (Bit Manipulation).

Reverse the bits of a 32-bit unsigned integer. For example,
43261596 is 00000010100101000001111010011100 in binary, and
reversed it becomes 00111001011110000010100101000000, which
is 964176192.
"""


def reverse_bits(n: int) -> int:
    """Return n with its 32 bits in reverse order.

    Build the answer one bit at a time: shift the result left
    to make room, copy the lowest bit of n into it, then shift
    n right. After 32 rounds every bit has moved to the mirror
    position. The loop must run the full 32 times even when n
    becomes zero early, otherwise leading zeros of the input
    (which become trailing zeros of the output) would be lost.
    """
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


if __name__ == "__main__":
    assert reverse_bits(0) == 0
    assert reverse_bits(43261596) == 964176192
    assert reverse_bits(4294967293) == 3221225471
    assert reverse_bits(1) == 2147483648
    assert reverse_bits(2147483648) == 1
    assert reverse_bits(4294967295) == 4294967295
    # reversing twice gives back the original
    assert reverse_bits(reverse_bits(123456789)) == 123456789
    print("all tests passed")
