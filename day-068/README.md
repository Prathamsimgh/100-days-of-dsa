# Day 68 — Word Break

**Topic:** Dynamic Programming

## Problem

Given a string `s` and a dictionary of words `word_dict`, return `True` if
`s` can be segmented into a sequence of one or more dictionary words. The
same word may be reused multiple times.

## Approach

Bottom-up DP over prefixes. `dp[i]` is `True` when the prefix `s[:i]` can be
segmented. `dp[0]` is `True` (the empty prefix). For each end position `i`,
check every split point `j < i`: if `dp[j]` is `True` and the substring
`s[j:i]` is a dictionary word, then `dp[i]` is `True`. Only split points
within the longest dictionary word of `i` need checking, which keeps the
inner loop short.

A recursive memoised version does the same work top-down; the iterative
table avoids recursion depth limits on long strings.

## Complexity

- Time: O(n · m · L) worst case, where n is the length of `s`, m the number
  of words and L the longest word — in practice bounded by O(n · L) with the
  max-length window.
- Space: O(n)

## Edge cases

- Empty string — segmentable by definition, returns `True`.
- A word that is a prefix of another (`"aaa"` vs `"aaaa"`) — both lengths
  are tried, so the split that works is found.
- Unsegmentable tail (`"catsandog"`) — `dp` stays `False` past the dead end.
