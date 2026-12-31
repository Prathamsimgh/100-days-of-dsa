# Day 90 — Reverse Bits

**Topic:** Bit Manipulation

## Problem

Reverse the bits of a 32-bit unsigned integer.

Example: `43261596` is `00000010100101000001111010011100` in
binary. Reversed it becomes `00111001011110000010100101000000`,
which is `964176192`.

## Approach

Build the answer one bit at a time, taking bits from the low
end of the input and appending them to the result:

1. Shift `result` left by one to make room for the next bit.
2. Copy the lowest bit of `n` into that space with `n & 1`.
3. Shift `n` right by one so the next bit becomes the lowest.
4. Repeat exactly 32 times.

Running the full 32 rounds matters: leading zeros in the input
become trailing zeros in the output, so stopping early when
`n` hits zero would give a shorter, wrong answer.

## Complexity

- Time: `O(1)` — always 32 iterations for a 32-bit input.
- Space: `O(1)` — just the result accumulator.

## Edge cases

- `0` reverses to `0`; all-ones (`4294967295`) reverses to itself.
- A single set bit at position 0 lands at position 31:
  `reverse_bits(1) == 2147483648`, and vice versa.
- Reversing twice returns the original value.
