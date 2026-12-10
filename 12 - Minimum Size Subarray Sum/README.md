# 12 - Minimum Size Subarray Sum

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array of positive integers `nums` and a positive integer `target`, return the minimal length of a contiguous subarray whose sum is greater than or equal to `target`. If no such subarray exists, return `0`.

## Approach

Use a **sliding window** with two pointers, `left` and `right`. Because all numbers are positive, adding an element can only increase the window sum and removing one can only decrease it. That lets us grow the window until it is big enough, then shrink it from the left as far as possible while it still qualifies.

## Step-by-Step Logic

1. Initialise `left = 0`, `current_sum = 0` and `min_length = float('inf')`.
2. For each `right` from `0` to `n - 1`:
   - Add `nums[right]` to `current_sum`.
   - While `current_sum >= target`:
     - Update `min_length = min(min_length, right - left + 1)`.
     - Subtract `nums[left]` from `current_sum` and move `left` one step right.
3. If `min_length` is still `inf`, no window ever reached `target`, so return `0`. Otherwise return `min_length`.

## Example Walkthrough

Input: `target = 7`, `nums = [2, 3, 1, 2, 4, 3]`

| right | added | current_sum before shrink | shrink steps | min_length |
|-------|-------|---------------------------|--------------|------------|
| 0 | 2 | 2 | none | inf |
| 1 | 3 | 5 | none | inf |
| 2 | 1 | 6 | none | inf |
| 3 | 2 | 8 | window `[0..3]` len 4, drop 2 -> sum 6, `left=1` | 4 |
| 4 | 4 | 10 | len 4 (`[1..4]`), drop 3 -> 7; len 3 (`[2..4]`), drop 1 -> 6, `left=3` | 3 |
| 5 | 3 | 9 | len 3 (`[3..5]`), drop 2 -> 7; len 2 (`[4..5]`), drop 4 -> 3, `left=5` | 2 |

Output: `2` (the subarray `[4, 3]`).

Input: `target = 11`, `nums = [1, 1, 1, 1]`: the sum never reaches `11`, `min_length` stays `inf`, so the output is `0`.

## Complexity

- **Time:** O(n). `right` visits each index once and `left` only moves forward, so each element is added and removed at most once.
- **Space:** O(1). Only a few integer variables are used.
