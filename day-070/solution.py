def min_distance(word1: str, word2: str) -> int:
    """Minimum insert / delete / replace operations to turn word1 into word2.

    dp[j] holds the edit distance between the processed prefix of word1
    and word2[:j]. Each new character of word1 updates the row in place,
    keeping the diagonal (previous row, previous column) aside before it
    is overwritten. Equal characters carry the diagonal across for free;
    otherwise the cheapest of delete (above), insert (left) and replace
    (diagonal) costs one extra operation.

    Time O(m * n), space O(n) for the single rolling row.
    """
    # keep the row as short as possible
    if len(word2) > len(word1):
        word1, word2 = word2, word1
    n = len(word2)
    dp = list(range(n + 1))

    for i, ch1 in enumerate(word1, start=1):
        prev_diag = dp[0]
        dp[0] = i
        for j, ch2 in enumerate(word2, start=1):
            above = dp[j]
            if ch1 == ch2:
                dp[j] = prev_diag
            else:
                dp[j] = 1 + min(above, dp[j - 1], prev_diag)
            prev_diag = above
    return dp[n]


if __name__ == "__main__":
    assert min_distance("horse", "ros") == 3
    assert min_distance("intention", "execution") == 5
    assert min_distance("", "") == 0
    assert min_distance("", "abc") == 3
    assert min_distance("abc", "") == 3
    assert min_distance("abc", "abc") == 0
    assert min_distance("a", "b") == 1
    assert min_distance("kitten", "sitting") == 3
    assert min_distance("flaw", "lawn") == 2
    print("all cases passed")
