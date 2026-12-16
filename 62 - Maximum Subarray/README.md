# 62 - Maximum Subarray

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums`, find the contiguous subarray (containing at least one number) with the largest sum, and return that sum.

## Approach

Kadane's algorithm. Track the best sum of a subarray that **ends at the current element** (`current_sum`), and the best sum seen anywhere so far (`max_sum`). At each element, either extend the previous subarray or start a new one at that element, whichever is larger.

## Step-by-Step Logic

1. Initialise `max_sum` and `current_sum` to `nums[0]`.
2. For each remaining `num`:
   - `current_sum = max(num, current_sum + num)`. If the running sum is negative, `num` alone is better, so the subarray restarts here.
   - `max_sum = max(max_sum, current_sum)`.
3. Return `max_sum`.

Starting from `nums[0]` (rather than 0) makes the solution correct when every number is negative.

## Example Walkthrough

Input: `nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`

| num | current_sum | max_sum |
|-----|-------------|---------|
| -2 (init) | -2 | -2 |
| 1 | max(1, -1) = 1 | 1 |
| -3 | max(-3, -2) = -2 | 1 |
| 4 | max(4, 2) = 4 | 4 |
| -1 | max(-1, 3) = 3 | 4 |
| 2 | max(2, 5) = 5 | 5 |
| 1 | max(1, 6) = 6 | 6 |
| -5 | max(-5, 1) = 1 | 6 |
| 4 | max(4, 5) = 5 | 6 |

Output: `6` (the subarray `[4, -1, 2, 1]`).

## Complexity

- **Time:** O(n). One pass over the array.
- **Space:** O(1). Only two integer variables are kept.
