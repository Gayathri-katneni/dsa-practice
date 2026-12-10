# 09 - Maximum Average Subarray I

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose length is equal to `k` that has the maximum average value, and return this value.

## Approach

Use a **fixed-size sliding window** of length `k`. Because every candidate subarray has the same length `k`, the one with the largest average is the one with the largest **sum**. So the code tracks sums and divides by `k` only once at the end.

Rather than re-summing `k` elements for every window, the sum is updated in O(1) by adding the element entering the window and removing the one leaving it.

## Step-by-Step Logic

1. Compute `window_sum = sum(nums[:k])`, the sum of the first window, and set `max_sum = window_sum`.
2. For each index `i` from `k` to `len(nums) - 1`:
   - Slide the window right by one: `window_sum += nums[i] - nums[i - k]`.
   - Update `max_sum = max(max_sum, window_sum)`.
3. Return `max_sum / k`.

## Example Walkthrough

Input: `nums = [1, 12, -5, -6, 50, 3]`, `k = 4`

Initial window `[1, 12, -5, -6]`: `window_sum = 2`, `max_sum = 2`.

| i | added | removed | window | window_sum | max_sum |
|---|-------|---------|--------|------------|---------|
| 4 | 50 | 1 | `[12, -5, -6, 50]` | 51 | 51 |
| 5 | 3 | 12 | `[-5, -6, 50, 3]` | 42 | 51 |

Output: `51 / 4 = 12.75`

## Complexity

- **Time:** O(n). The first window costs O(k) and each of the remaining n - k slides costs O(1).
- **Space:** O(k) as written, because `nums[:k]` creates a temporary slice. The sliding-window logic itself needs only O(1) extra variables.
