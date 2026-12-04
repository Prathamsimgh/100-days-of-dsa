def climb_stairs(n: int) -> int:
    """Return the number of distinct ways to climb n stairs.

    Each step you can climb either 1 or 2 stairs. The number of ways
    to reach step i is the sum of the ways to reach steps i - 1 and
    i - 2, so the answer is the (n + 1)-th Fibonacci number. Keep only
    the previous two counts. O(n) time, O(1) space.
    """
    if n <= 1:
        return 1
    prev, curr = 1, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr


if __name__ == "__main__":
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(4) == 5
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    assert climb_stairs(45) == 1836311903
    print("all cases passed")
