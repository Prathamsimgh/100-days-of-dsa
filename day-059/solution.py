from collections import defaultdict, deque
from typing import Dict, List, Set


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    """Return the length of the shortest transformation sequence.

    Each step changes exactly one letter and every intermediate word
    must appear in ``word_list``. The length counts both the begin and
    end words, so a direct one-letter change is a ladder of length 2.

    Build a graph where words are connected when they differ by one
    letter, then BFS from the begin word. To find neighbours fast,
    bucket words by their wildcard patterns (e.g. ``h*t`` groups
    ``hot`` and ``hit``) — every word in a pattern's bucket is one
    letter away from every other word in it. BFS visits words in
    order of ladder length, so the first time the end word is reached
    the step count is the shortest possible.
    """
    words = set(word_list)
    if end_word not in words:
        return 0

    patterns: Dict[str, List[str]] = defaultdict(list)
    for word in words:
        for i in range(len(word)):
            patterns[word[:i] + "*" + word[i + 1:]].append(word)

    queue: deque = deque([(begin_word, 1)])
    seen: Set[str] = {begin_word}
    while queue:
        word, steps = queue.popleft()
        if word == end_word:
            return steps
        for i in range(len(word)):
            for nxt in patterns[word[:i] + "*" + word[i + 1:]]:
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, steps + 1))
    return 0


if __name__ == "__main__":
    # Classic example from the problem statement
    assert ladder_length(
        "hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]
    ) == 5
    # End word missing from the list — no ladder exists
    assert ladder_length(
        "hit", "cog", ["hot", "dot", "dog", "lot", "log"]
    ) == 0
    # Direct one-letter change
    assert ladder_length("hit", "hot", ["hot"]) == 2
    # Begin and end are the same word
    assert ladder_length("hit", "hit", ["hit"]) == 1
    # Single-letter words
    assert ladder_length("a", "c", ["a", "b", "c"]) == 2
    # A longer chain through a shared pattern
    assert ladder_length(
        "cold", "warm", ["cord", "card", "ward", "warm"]
    ) == 5
    print("all cases passed")
