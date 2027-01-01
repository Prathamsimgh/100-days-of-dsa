# Day 91 — Pow(x, n)

**Topic:** Bit Manipulation & Math

## Problem

Implement `pow(x, n)`, which calculates `x` raised to the
power `n`. The exponent `n` is an integer and can be negative.

Example: `2.0 ** 10 = 1024.0`, `2.0 ** -2 = 0.25`.

## Approach

Multiplying `x` by itself `n` times works but takes `O(n)`
multiplications. Binary exponentiation uses the bits of `n`
instead: any exponent breaks down into powers of two, so
squaring the base each step gives `x, x^2, x^4, x^8, ...`,
and the answer is the product of the terms where `n` has a
set bit.

1. If `n` is negative, invert the base (`x = 1 / x`) and
   flip `n` positive, since `x ** -n == (1 / x) ** n`.
2. While `n` is non-zero, check its lowest bit with `n & 1`;
   if set, multiply the current base into the result.
3. Square the base and shift `n` right by one.
4. Return the result.

## Complexity

- Time: `O(log n)` — one iteration per bit of the exponent.
- Space: `O(1)` — just the result accumulator.

## Edge cases

- `n == 0` returns `1.0` for any base, including `0.0`.
- Negative bases keep their sign: odd exponents stay
  negative, even exponents come out positive.
- Huge exponents like `2147483647` finish in about 31 steps
  instead of billions of multiplications.
