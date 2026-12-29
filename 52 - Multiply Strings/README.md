# 52 - Multiply Strings

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given two non-negative integers `num1` and `num2` represented as strings, return their product, also as a string. The numbers may be too large to convert directly to integers, so the multiplication is done digit by digit.

## Approach

**Grade-school long multiplication using a digit array.** Allocate a result array of `m + n` digits (the product of an `m`-digit and an `n`-digit number has at most `m + n` digits). The product of `num1[i]` and `num2[j]` always lands in positions `i + j` (carry) and `i + j + 1` (ones digit), so each partial product can be added into the array directly with carries handled on the fly.

## Step-by-Step Logic

1. If either input is `"0"`, return `"0"` immediately.
2. Create `res = [0] * (m + n)`.
3. Loop `i` from `m - 1` down to `0` and `j` from `n - 1` down to `0`:
   - `product = digit1 * digit2`
   - `p1 = i + j`, `p2 = i + j + 1`
   - `total = product + res[p2]` (include what is already stored at the ones position)
   - `res[p2] = total % 10`
   - `res[p1] += total // 10` (carry goes to the next more significant slot)
4. Skip leading zeros in `res` (`start` pointer).
5. Join the remaining digits into a string and return it.

## Example Walkthrough

Input: `num1 = "123"`, `num2 = "456"` (`res` has 6 slots, starting `[0,0,0,0,0,0]`)

| i (digit) | j (digit) | product | p1,p2 | total | res after |
|---|---|---|---|---|---|
| 2 (3) | 2 (6) | 18 | 4,5 | 18 | `[0,0,0,0,1,8]` |
| 2 (3) | 1 (5) | 15 | 3,4 | 16 | `[0,0,0,1,6,8]` |
| 2 (3) | 0 (4) | 12 | 2,3 | 13 | `[0,0,1,3,6,8]` |
| 1 (2) | 2 (6) | 12 | 3,4 | 18 | `[0,0,1,4,8,8]` |
| 1 (2) | 1 (5) | 10 | 2,3 | 14 | `[0,0,2,4,8,8]` |
| 1 (2) | 0 (4) | 8 | 1,2 | 10 | `[0,1,0,4,8,8]` |
| 0 (1) | 2 (6) | 6 | 2,3 | 10 | `[0,1,1,0,8,8]` |
| 0 (1) | 1 (5) | 5 | 1,2 | 6 | `[0,1,6,0,8,8]` |
| 0 (1) | 0 (4) | 4 | 0,1 | 5 | `[0,5,6,0,8,8]` |

Strip the leading zero: `"56088"`. Indeed `123 * 456 = 56088`.

## Complexity

- **Time:** O(m * n), one constant-time step per pair of digits.
- **Space:** O(m + n) for the result array.
