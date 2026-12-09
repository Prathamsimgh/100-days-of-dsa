from typing import List


def word_break(s: str, word_dict: List[str]) -> bool:
    """Return True if s can be segmented into words from word_dict.

    dp[i] is True when the prefix s[:i] can be segmented. For each end
    position i, try every word that ends there: if the word matches the
    tail and the prefix before it is segmentable, dp[i] is True.
    O(n * m * L) time where m is the number of words and L the max word
    length, O(n) space.
    """
    words = set(word_dict)
    max_len = max((len(w) for w in words), default=0)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(max(0, i - max_len), i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[len(s)]


if __name__ == "__main__":
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    assert word_break("", ["a"]) is True
    assert word_break("aaaaaaa", ["aaaa", "aaa"]) is True
    print("all cases passed")
