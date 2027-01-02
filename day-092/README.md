# Day 92 — Sum of Two Integers

**Topic:** Bit Manipulation & Math

## Problem

Add two integers without using the `+` or `-` operators.

Examples: `5 + 3 = 8`, `-2 + 3 = 1`.

## Approach

Split addition into two parts, the way a hardware adder does:

1. `a ^ b` adds the bits ignoring carries (`1 ^ 1 = 0`).
2. `(a & b) << 1` is the carry — a carry is generated exactly
   where both bits are `1`, and it moves one position left.
3. Repeat with the xor result and the carry until the carry
   is zero.

Python integers have unlimited width, so a negative input
would produce carries forever. Masking with `0xFFFFFFFF`
after every step simulates 32-bit two's complement. If the
final result has the sign bit set (greater than `0x7FFFFFFF`),
subtract `2**32` to get the negative value back.

## Complexity

- Time: `O(1)` — at most 32 rounds for 32-bit inputs.
- Space: `O(1)` — only the two operands and the carry.

## Edge cases

- `0 + 0 = 0`: the loop never runs.
- Opposite signs cancel: `7 + (-7) = 0`, the carry chain
  eventually shifts out of the 32-bit mask.
- Both negative: `-5 + (-3) = -8`, handled by the sign-bit
  conversion at the end.
