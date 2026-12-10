# 21 - Reverse Integer

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a signed 32-bit integer `x`, return `x` with its digits reversed. If reversing `x` causes the value to go outside the signed 32-bit integer range `[-2^31, 2^31 - 1]`, return `0`.

## Approach

Handle the sign separately, then reverse the digits of the absolute value arithmetically (no string conversion) by repeatedly peeling off the last digit with `% 10` and appending it to the result with `* 10 + digit`. Finally, check the result against the 32-bit bounds.

## Step-by-Step Logic

1. Define `INT_MIN = -2**31` and `INT_MAX = 2**31 - 1`.
2. Record `sign = -1` if `x < 0`, otherwise `1`, then set `x = abs(x)`.
3. Set `reversed_num = 0`. While `x > 0`:
   - `digit = x % 10` (the last digit).
   - `reversed_num = reversed_num * 10 + digit`.
   - `x //= 10` (drop the last digit).
4. Compute `result = sign * reversed_num`.
5. If `result` is below `INT_MIN` or above `INT_MAX`, return `0`; otherwise return `result`. Python integers do not overflow, so the range check is done after the reversal.

## Example Walkthrough

Input: `x = -120`

- `sign = -1`, `x = 120`.

| x | digit | reversed_num after |
|---|-------|--------------------|
| 120 | 0 | 0 |
| 12 | 2 | 2 |
| 1 | 1 | 21 |

- `result = -1 * 21 = -21`, which is within range. Output: `-21`.

Input: `x = 1534236469`: the reversal is `9646324351`, which is greater than `INT_MAX` (`2147483647`), so the output is `0`.

## Complexity

- **Time:** O(log x), or O(d) for `d` digits. The loop runs once per decimal digit.
- **Space:** O(1). Only a few integer variables are used.
