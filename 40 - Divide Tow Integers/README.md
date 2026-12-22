# 40 - Divide Two Integers

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given two integers `dividend` and `divisor`, divide them and return the quotient, truncated toward zero. The result must fit in the signed 32-bit integer range `[-2^31, 2^31 - 1]`; if it overflows, it is clamped to that range. Multiplication, division and modulo operators are not meant to be used to compute the result.

## Approach

**Repeated subtraction accelerated by bit shifting.** Subtracting `divisor` one at a time is too slow for large inputs. Instead, double the divisor with a left shift (`<< 1`) until doubling again would exceed what remains of the dividend. Subtract that large chunk once and add the matching power of two to the quotient. Repeat with the remainder.

The sign is handled separately: the work is done on absolute values and the sign is applied at the end.

## Step-by-Step Logic

1. Handle the only overflow case: if `dividend == -2^31` and `divisor == -1`, return `2^31 - 1`.
2. Record the sign: `is_positive = (dividend > 0) == (divisor > 0)`.
3. Work with `dvd = abs(dividend)` and `dvs = abs(divisor)`, and start `quotient = 0`.
4. While `dvd >= dvs`:
   1. Set `temp_dvs = dvs` and `multiple = 1`.
   2. While `dvd >= (temp_dvs << 1)`, double both `temp_dvs` and `multiple`.
   3. Subtract `temp_dvs` from `dvd` and add `multiple` to `quotient`.
5. Apply the sign: `result = quotient` if positive, otherwise `-quotient`.
6. Clamp with `min(max(INT_MIN, result), INT_MAX)` and return.

## Example Walkthrough

Input: `dividend = 10`, `divisor = 3`. The signs match, so the result is positive.

| Outer pass | dvd (start) | largest `temp_dvs` | `multiple` | dvd (after) | quotient |
|-----------|-------------|--------------------|-----------|-------------|----------|
| 1 | 10 | 6 (3 -> 6; 12 > 10 stops) | 2 | 4 | 2 |
| 2 | 4 | 3 (6 > 4 stops) | 1 | 1 | 3 |

Now `dvd = 1 < 3`, so the loop ends. The output is `3`.

Input: `dividend = 7`, `divisor = -3`. The signs differ, so `is_positive` is `False`. On absolute values `7 / 3`: the first pass takes `6` with `multiple = 2` (dvd becomes 1, quotient 2), then the loop ends. The result is `-2`, which is 7 / -3 truncated toward zero.

Input: `dividend = -2^31`, `divisor = -1` returns `2^31 - 1` through the early overflow check.

## Complexity

- **Time:** O(log^2 n), where `n` is the magnitude of the dividend. Each outer pass removes at least the highest set bit of the quotient, so there are at most O(log n) passes. Each pass does up to O(log n) doublings.
- **Space:** O(1). Only a few integer variables are used.
