# 42 - Search in Rotated Sorted Array

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums` that was sorted in ascending order (with distinct values) and then rotated at an unknown pivot, and an integer `target`, return the index of `target` in `nums`, or `-1` if it is not present. The solution is expected to run in O(log n) time.

## Approach

Use binary search. In a rotated sorted array, at least one half around `mid` is always sorted. At each step, determine which half is sorted, check whether `target` lies inside that sorted half, and discard the other half accordingly.

## Step-by-Step Logic

1. Set `left = 0` and `right = len(nums) - 1`.
2. While `left <= right`, compute `mid = (left + right) // 2`.
3. If `nums[mid] == target`, return `mid`.
4. If `nums[left] <= nums[mid]`, the left half `[left, mid]` is sorted:
   - If `nums[left] <= target < nums[mid]`, the target is in the left half, so `right = mid - 1`.
   - Otherwise, search the right half: `left = mid + 1`.
5. Else the right half `[mid, right]` is sorted:
   - If `nums[mid] < target <= nums[right]`, the target is in the right half, so `left = mid + 1`.
   - Otherwise, search the left half: `right = mid - 1`.
6. If the loop ends without finding the target, return `-1`.

## Example Walkthrough

Input: `nums = [4, 5, 6, 7, 0, 1, 2]`, `target = 0`

| left | right | mid | nums[mid] | Sorted half | Action |
|------|-------|-----|-----------|-------------|--------|
| 0 | 6 | 3 | 7 | left (`4 <= 7`) | `4 <= 0 < 7` is false, so `left = 4` |
| 4 | 6 | 5 | 1 | left (`0 <= 1`) | `0 <= 0 < 1` is true, so `right = 4` |
| 4 | 4 | 4 | 0 | n/a | `nums[mid] == target`, return `4` |

Output: `4`.

## Complexity

- **Time:** O(log n). The search range is halved on every iteration.
- **Space:** O(1). Only a few index variables are used.
