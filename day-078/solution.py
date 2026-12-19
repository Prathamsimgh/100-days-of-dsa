"""Day 78 - Partition Labels (Greedy).

Given a string s, partition it into as many parts as possible so that
each letter appears in at most one part. Return the sizes of the parts
in order. For example "ababcbacadefegdehijhklij" splits into
"ababcbaca", "defegde", "hijhklij" -> [9, 7, 8].
"""


def partition_labels(s: str) -> list[int]:
    """Return the sizes of the finest valid partition of s.

    A part can only end once every letter inside it has had its last
    occurrence. So record the last index of each letter, then scan
    while extending the current part's required end to cover the last
    occurrence of every letter seen so far. The moment the scan index
    reaches that end, no letter in the part appears later, and cutting
    there is both safe and greedy-optimal: any valid first part must
    reach at least this far, and cutting at the earliest such point
    leaves the most room for further parts.
    """
    last = {ch: i for i, ch in enumerate(s)}

    parts: list[int] = []
    start = 0
    end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            parts.append(end - start + 1)
            start = i + 1
    return parts


if __name__ == "__main__":
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert partition_labels("eccbbbbdec") == [10]
    assert partition_labels("a") == [1]
    assert partition_labels("abc") == [1, 1, 1]
    assert partition_labels("aaaa") == [4]
    assert partition_labels("abac") == [3, 1]
    assert partition_labels("") == []
    print("all tests passed")
