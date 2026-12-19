# Day 78 — Partition Labels

**Topic:** Greedy

## Problem

Given a string `s`, partition it into as many parts as possible so
that each letter appears in at most one part. Return the sizes of the
parts in order.

Example: `s = "ababcbacadefegdehijhklij"` → `[9, 7, 8]`, splitting
into `"ababcbaca"`, `"defegde"`, and `"hijhklij"`. A split like
`"ababcbacadefegde"` + `"hijhklij"` is also valid but has fewer parts,
and cutting inside the first block would strand a later `a`, `b`, or
`c` outside its part.

## Approach

A part can only end once every letter inside it has had its last
occurrence, which suggests a greedy earliest-cut scan:

1. Record the last index of each letter in one pass.
2. Scan again, keeping `end` = the farthest last-occurrence among the
   letters seen in the current part. Each new letter can only push
   `end` further right.
3. When the scan index reaches `end`, no letter in the current part
   appears later, so cut there and start a fresh part.

This cut is forced, not just safe: any valid part covering the start
must extend at least to `end`, so the earliest legal cut leaves the
longest possible suffix and therefore the most parts overall.

## Complexity

- Time: `O(n)` — two linear passes over the string.
- Space: `O(1)` — the last-occurrence table holds at most 26 letters
  (output list aside).

## Edge cases

- Empty string: no parts, return `[]`.
- All distinct letters: every letter is its own part.
- One repeated letter: the whole string is a single part.
- A letter whose last occurrence is the final character forces the
  last part to run to the end of the string.
