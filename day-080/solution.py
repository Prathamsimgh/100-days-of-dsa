"""Day 80 - Candy (Greedy).

There are n children in a line, each with a rating. Every child must
get at least one candy, and a child with a higher rating than a
neighbour must get more candies than that neighbour. Return the
minimum total number of candies needed. For example ratings
[1, 0, 2] needs 5 candies: [2, 1, 2].
"""


def candy(ratings: list[int]) -> int:
    """Return the minimum candies satisfying both neighbour rules.

    Two greedy passes. Left to right: each child gets one more than
    the left neighbour when rated higher, else one. Right to left:
    apply the same rule against the right neighbour, but only ever
    raise a count, never lower it, so the left rule stays satisfied.
    Each pass fixes one direction, and no count is ever higher than
    the longer rising run ending there forces it to be, so the total
    is minimal.
    """
    n = len(ratings)
    if n == 0:
        return 0

    candies = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)


if __name__ == "__main__":
    assert candy([1, 0, 2]) == 5
    assert candy([1, 2, 2]) == 4
    assert candy([1]) == 1
    assert candy([1, 2, 3, 4]) == 10
    assert candy([4, 3, 2, 1]) == 10
    assert candy([1, 3, 2, 2, 1]) == 7
    assert candy([2, 2, 2]) == 3
    assert candy([]) == 0
    print("all tests passed")
