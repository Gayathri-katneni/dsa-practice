# 75 - Plus One

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given a large integer represented as an array of digits `digits`, where `digits[i]` is the i-th digit and the digits are ordered from most significant to least significant. Add one to the integer and return the resulting array of digits.

## Approach

**Right-to-left scan with carry handling.** Adding one only affects the trailing run of `9`s:

- A digit less than `9` can absorb the `+1` without producing a carry, so we increment it and finish.
- A `9` becomes `0` and passes the carry one position to the left.
- If every digit was `9`, the carry falls off the front and the result needs one extra leading `1`.

The array is modified in place.

## Step-by-Step Logic

1. Loop `i` from `len(digits) - 1` down to `0`.
2. If `digits[i] < 9`, add `1` to it and return `digits` immediately.
3. Otherwise (the digit is `9`), set `digits[i] = 0` and continue left with the carry.
4. If the loop finishes, all digits were `9` and are now `0`. Return `[1] + digits`.

## Example Walkthrough

Input: `digits = [1, 2, 9]`

| i | digits[i] | action |
|---|-----------|--------|
| 2 | 9 | set to `0`, carry on: `[1, 2, 0]` |
| 1 | 2 | `2 < 9`, increment to `3`, return `[1, 3, 0]` |

Input: `digits = [9, 9]`

| i | digits[i] | action |
|---|-----------|--------|
| 1 | 9 | set to `0`: `[9, 0]` |
| 0 | 9 | set to `0`: `[0, 0]` |

The loop ends, so the result is `[1] + [0, 0] = [1, 0, 0]`.

## Complexity

- **Time:** O(n). In the worst case (all nines) every digit is visited once. The final `[1] + digits` also costs O(n).
- **Space:** O(1) extra in the common case, since the array is updated in place. The all-nines case builds a new list of size n + 1.
