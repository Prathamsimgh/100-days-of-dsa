from typing import List


def find_cheapest_price(n: int, flights: List[List[int]], src: int,
                        dst: int, k: int) -> int:
    """Return the cheapest price from src to dst with at most k stops.

    Bellman-Ford limited to k + 1 edges: each round relaxes every flight
    once using the previous round's prices, so a route can only gain one
    more flight per round. Plain Dijkstra cannot be used here because
    the cheapest path may use more stops than a pricier one.
    Time O(k * E), space O(n).
    """
    INF = float("inf")
    prices = [INF] * n
    prices[src] = 0
    for _ in range(k + 1):
        next_prices = prices[:]
        for u, v, w in flights:
            if prices[u] != INF and prices[u] + w < next_prices[v]:
                next_prices[v] = prices[u] + w
        prices = next_prices
    return -1 if prices[dst] == INF else prices[dst]


if __name__ == "__main__":
    assert find_cheapest_price(
        4,
        [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]],
        0, 3, 1) == 700
    assert find_cheapest_price(
        3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1) == 200
    assert find_cheapest_price(
        3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0) == 500
    # unreachable destination
    assert find_cheapest_price(3, [[0, 1, 100]], 0, 2, 1) == -1
    # direct flight only, no stops allowed
    assert find_cheapest_price(2, [[0, 1, 50]], 0, 1, 0) == 50
    print("all cases passed")
