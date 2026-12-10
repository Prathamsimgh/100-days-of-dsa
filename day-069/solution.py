def num_decodings(s: str) -> int:
    """Return the number of ways to decode string s into letters.

    A = 1, B = 2, ..., Z = 26. A single digit 1-9 maps to one letter;
    a pair 10-26 maps to one letter. '0' can never stand alone.

    dp[i] = number of ways to decode the first i characters.
    dp[i] = dp[i-1] if s[i-1] != '0' (take last digit alone)
          + dp[i-2] if s[i-2:i] is in 10..26 (take last two digits).
    Only two previous values are needed, so O(1) space.
    """
    if not s or s[0] == "0":
        return 0

    prev2, prev1 = 1, 1  # dp[0], dp[1]
    for i in range(1, len(s)):
        current = 0
        if s[i] != "0":
            current += prev1
        if s[i - 1] != "0" and int(s[i - 1 : i + 1]) <= 26:
            current += prev2
        if current == 0:
            return 0
        prev2, prev1 = prev1, current
    return prev1


if __name__ == "__main__":
    assert num_decodings("12") == 2  # AB or L
    assert num_decodings("226") == 3  # BZ, VF, BBF
    assert num_decodings("06") == 0  # leading zero is invalid
    assert num_decodings("10") == 1  # only J
    assert num_decodings("27") == 1  # only BG, 27 > 26
    assert num_decodings("11106") == 2
    print("all cases passed")
