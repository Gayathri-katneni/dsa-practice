# 76 - Add Binary

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given two binary strings `a` and `b`, return their sum as a binary string.

## Approach

**Grade-school addition from the least significant digit, with a carry.** Two pointers start at the last character of each string and move left. At each position the two digits and the carry are added, the low bit of the total is recorded, and the high bit becomes the next carry.

The loop continues while either string has digits left or a carry remains, so strings of different lengths and a final carry-out are handled without special cases.

## Step-by-Step Logic

1. Set `result = []`, `carry = 0`, `i = len(a) - 1`, `j = len(b) - 1`.
2. While `i >= 0` or `j >= 0` or `carry` is non-zero:
   1. Start with `total = carry`.
   2. If `i >= 0`, add `int(a[i])` to `total` and decrement `i`.
   3. If `j >= 0`, add `int(b[j])` to `total` and decrement `j`.
   4. Append `str(total % 2)` to `result`.
   5. Set `carry = total // 2`.
3. The digits were produced from least to most significant, so reverse `result` and join it: `"".join(result[::-1])`.

## Example Walkthrough

Input: `a = "1010"`, `b = "1011"`

| step | a digit | b digit | carry in | total | bit appended | carry out |
|------|---------|---------|----------|-------|--------------|-----------|
| 1 | 0 | 1 | 0 | 1 | `1` | 0 |
| 2 | 1 | 1 | 0 | 2 | `0` | 1 |
| 3 | 0 | 0 | 1 | 1 | `1` | 0 |
| 4 | 1 | 1 | 0 | 2 | `0` | 1 |
| 5 | none | none | 1 | 1 | `1` | 0 |

`result = ['1', '0', '1', '0', '1']`. Reversed, this gives `"10101"` (10 + 11 = 21 in decimal).

## Complexity

- **Time:** O(max(n, m)), where `n` and `m` are the lengths of `a` and `b`. Each position is processed once, plus at most one extra step for the final carry.
- **Space:** O(max(n, m)) for the `result` list, which holds one character per output digit.
