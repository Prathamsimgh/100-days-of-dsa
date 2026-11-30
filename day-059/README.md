# Day 59 — Word Ladder

**Topic:** Graphs

## Problem

Given a `beginWord`, an `endWord`, and a dictionary `wordList`, find the
length of the shortest transformation sequence from `beginWord` to
`endWord`. Each step changes exactly one letter, and every intermediate
word must appear in `wordList`. Return 0 if no such sequence exists.
The length counts both the begin and end words.

## Approach

Treat the words as a graph: two words are connected when they differ
by exactly one letter, and the answer is the shortest path from the
begin word to the end word — a BFS. The naive way to find neighbours
is to compare each word against every other word, which is slow.
Instead, bucket the words by wildcard patterns: replace each position
in turn with `*`, so `hot` lands in the buckets `*ot`, `h*t` and
`ho*`. Every word sharing a bucket differs from the others by one
letter, so neighbours are a single dict lookup away. BFS from the
begin word (starting at length 1), marking words visited so no word
is queued twice; the first time the end word is dequeued, its step
count is the shortest ladder. If the end word is not in the list at
all, there is no ladder.

## Complexity

- **Time:** O(N * L^2) — N words of length L, each word contributes L
  patterns and building each pattern string costs O(L). BFS itself
  visits each word once.
- **Space:** O(N * L) — the pattern buckets plus the BFS queue and
  visited set.

## Edge cases

- The end word is not in the list — return 0 immediately.
- A direct one-letter change is a ladder of length 2.
- Begin and end are the same word — the ladder is just that word.
- Single-letter words: the whole alphabet collapses into one bucket.
- A chain can branch through many words sharing a pattern, but the
  visited set keeps BFS from re-processing any of them.
