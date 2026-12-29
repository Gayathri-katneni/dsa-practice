# 59 - Pow(x, n)

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Implement `myPow(x, n)`, which computes `x` raised to the power `n` (`x^n`), where `x` is a float and `n` is an integer (possibly negative).

## Approach

**Iterative binary exponentiation (exponentiation by squaring).** Write `n` in binary. `x^n` is the product of `x^(2^k)` for every bit `k` that is set in `n`. Keep a running value `current_product` that is squared each iteration (`x, x^2, x^4, x^8, ...`) and multiply it into `result` whenever the current lowest bit of `n` is 1. This needs only O(log n) multiplications instead of n.

## Step-by-Step Logic

1. If `n < 0`, replace `x` with `1 / x` and `n` with `-n`, since `x^(-n) = (1/x)^n`.
2. Initialize `result = 1.0` and `current_product = x`.
3. While `n > 0`:
   - If `n` is odd (`n % 2 == 1`), multiply `result` by `current_product`.
   - Square `current_product`.
   - Halve `n` with integer division (`n //= 2`).
4. Return `result`.

## Example Walkthrough

Input: `x = 2`, `n = 10` (binary `1010`)

| n | n odd? | result | current_product (after squaring) |
|---|---|---|---|
| 10 | no | 1 | 4 |
| 5 | yes | 4 | 16 |
| 2 | no | 4 | 256 |
| 1 | yes | 1024 | 65536 |
| 0 | loop ends | 1024 | |

Output: `1024.0` (`2^2 * 2^8 = 4 * 256`).

Negative exponent: `x = 2`, `n = -2` becomes `x = 0.5`, `n = 2`. `n = 2` is even, so `current_product` becomes `0.25` and `n = 1`; `n = 1` is odd, so `result = 0.25`. Output: `0.25`.

## Complexity

- **Time:** O(log |n|), since `n` is halved every iteration.
- **Space:** O(1), using only a few variables.
