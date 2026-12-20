"""Day 79 - Minimum Number of Arrows to Burst Balloons (Greedy).

Balloons are intervals [x_start, x_end] on a wall. An arrow shot
vertically at x bursts every balloon with x_start <= x <= x_end.
Return the minimum number of arrows needed to burst all balloons.
For example [[10,16],[2,8],[1,6],[7,12]] needs 2 arrows: one at
x = 6 bursts the second and third, one at x = 11 bursts the rest.
"""


def find_min_arrow_shots(points: list[list[int]]) -> int:
    """Return the minimum arrows needed to burst every balloon.

    Sort by right endpoint and always shoot at the earliest finishing
    balloon's right edge. That shot bursts every balloon overlapping
    that point, and no optimal solution can use a shot further left
    for that balloon, so the greedy choice never hurts: it covers at
    least as many of the remaining balloons as any other first shot.
    Then skip everything already burst and repeat.
    """
    if not points:
        return 0

    balloons = sorted(points, key=lambda p: p[1])
    arrows = 1
    shot_x = balloons[0][1]
    for start, end in balloons[1:]:
        if start > shot_x:
            arrows += 1
            shot_x = end
    return arrows


if __name__ == "__main__":
    assert find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert find_min_arrow_shots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert find_min_arrow_shots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    assert find_min_arrow_shots([[1, 10]]) == 1
    assert find_min_arrow_shots([[1, 5], [2, 3], [4, 6]]) == 2
    assert find_min_arrow_shots([[-5, -1], [-3, 0], [1, 2]]) == 2
    assert find_min_arrow_shots([]) == 0
    print("all tests passed")
