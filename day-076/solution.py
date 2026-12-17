"""Day 76 - Gas Station (Greedy).

There are n gas stations on a circular route. gas[i] is the fuel at
station i and cost[i] is the fuel needed to drive to station i + 1.
Return the starting station index that lets the car complete the
circuit, or -1 if it is impossible. The answer is unique if it exists.
"""


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    """Return the only feasible starting station, or -1.

    Two facts settle it in one pass. If total gas is below total cost,
    no start can work. Otherwise a valid start exists, and whenever the
    running tank from a candidate start dips below zero at station i,
    every station up to i is ruled out as a start too - each would
    reach i with no more fuel than the current candidate had. So the
    next candidate is i + 1 and the tank restarts empty there.
    """
    if sum(gas) < sum(cost):
        return -1

    start = 0
    tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start


if __name__ == "__main__":
    assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
    assert can_complete_circuit([5], [4]) == 0
    assert can_complete_circuit([4], [5]) == -1
    assert can_complete_circuit([3, 1, 1], [1, 2, 2]) == 0
    assert can_complete_circuit([1, 1, 1], [1, 1, 1]) == 0
    assert can_complete_circuit([2, 0, 3], [1, 2, 2]) == 2
    print("all tests passed")
