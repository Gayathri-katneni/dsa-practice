# 51 - Trapping Rain Water

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a list `height` of `n` non-negative integers representing an elevation map where each bar has width 1, compute how much water can be trapped after raining.

## Approach

Use two pointers moving inward from both ends, tracking the tallest bar seen so far on each side (`left_max` and `right_max`). The water above a bar is limited by the shorter of the tallest bars on its two sides. By always advancing the side with the smaller running maximum, that side's limit is already known to be correct, so water can be computed in a single pass without extra arrays.

## Step-by-Step Logic

1. If `height` is empty, return `0`.
2. Set `left = 0`, `right = len(height) - 1`, `left_max = height[left]`, `right_max = height[right]`, and `water_trapped = 0`.
3. While `left < right`:
   - If `left_max < right_max`: move `left` one step right, update `left_max = max(left_max, height[left])`, and add `left_max - height[left]` to `water_trapped`.
   - Otherwise: move `right` one step left, update `right_max = max(right_max, height[right])`, and add `right_max - height[right]` to `water_trapped`.
4. Return `water_trapped`.

## Example Walkthrough

Input: `height = [0,1,0,2,1,0,1,3,2,1,2,1]`

Start: `left = 0`, `right = 11`, `left_max = 0`, `right_max = 1`, `water = 0`.

| Step | Move | Bar height | Max after update | Water added | Total |
|------|------|-----------|------------------|-------------|-------|
| 1 | left to 1 | 1 | left_max = 1 | 0 | 0 |
| 2 | right to 10 | 2 | right_max = 2 | 0 | 0 |
| 3 | left to 2 | 0 | left_max = 1 | 1 | 1 |
| 4 | left to 3 | 2 | left_max = 2 | 0 | 1 |
| 5 | right to 9 | 1 | right_max = 2 | 1 | 2 |
| 6 | right to 8 | 2 | right_max = 2 | 0 | 2 |
| 7 | right to 7 | 3 | right_max = 3 | 0 | 2 |
| 8 | left to 4 | 1 | left_max = 2 | 1 | 3 |
| 9 | left to 5 | 0 | left_max = 2 | 2 | 5 |
| 10 | left to 6 | 1 | left_max = 2 | 1 | 6 |
| 11 | left to 7 | 3 | left_max = 3 | 0 | 6 |

Now `left == right == 7`, so the loop ends. Output: `6`.

## Complexity

- **Time:** O(n). Each element is visited at most once as the pointers converge.
- **Space:** O(1). Only a few variables are used.
