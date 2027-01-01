"""Day 91 - Pow(x, n) (Bit Manipulation & Math).

Compute x raised to the power n, where n can be negative.
For example, 2.0 ** 10 = 1024.0 and 2.0 ** -2 = 0.25.
"""


def my_pow(x: float, n: int) -> float:
    """Return x ** n using binary exponentiation.

    Multiplying x by itself n times is O(n). Instead, square
    the base each step and multiply it into the answer only
    when the current bit of the exponent is set, the same way
    n breaks down into powers of two. That brings it down to
    O(log n) multiplications.

    A negative exponent is handled by inverting the base once
    up front: x ** -n == (1 / x) ** n.
    """
    if n < 0:
        x = 1.0 / x
        n = -n

    result = 1.0
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result


if __name__ == "__main__":
    assert my_pow(2.0, 10) == 1024.0
    assert my_pow(2.0, -2) == 0.25
    assert abs(my_pow(2.1, 3) - 9.261) < 1e-9
    assert my_pow(5.0, 0) == 1.0
    assert my_pow(0.0, 5) == 0.0
    assert my_pow(-2.0, 3) == -8.0
    assert my_pow(-2.0, 4) == 16.0
    assert my_pow(1.0, 2147483647) == 1.0
    assert abs(my_pow(0.5, -3) - 8.0) < 1e-12
    print("all tests passed")
