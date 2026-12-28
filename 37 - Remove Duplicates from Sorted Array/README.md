# 37 - Remove Duplicates from Sorted Array

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums` sorted in non-decreasing order, remove the duplicates **in-place** so that each unique element appears only once, keeping the relative order. Return `k`, the number of unique elements. The first `k` positions of `nums` must hold the unique values; what remains after index `k` does not matter.

## Approach

Use the **two-pointer (read/write)** technique. Because the array is sorted, duplicates are always adjacent, so a value is new exactly when it differs from the element just before it.

- `i` scans the array (read pointer).
- `k` is the next write position, and also the count of unique elements found so far.

## Step-by-Step Logic

1. If `nums` is empty, return `0`.
2. Set `k = 1` (the first element is always unique).
3. For each index `i` from `1` to `len(nums) - 1`:
   - If `nums[i] != nums[i - 1]`, it is a new value: write it with `nums[k] = nums[i]`, then `k += 1`.
   - Otherwise it is a duplicate and is skipped.
4. Return `k`.

## Example Walkthrough

Input: `nums = [0, 0, 1, 1, 2]`

| i | nums[i] | nums[i-1] | action | nums after | k after |
|---|---------|-----------|--------|------------|---------|
| 1 | 0 | 0 | duplicate, skip | `[0, 0, 1, 1, 2]` | 1 |
| 2 | 1 | 0 | `nums[1] = 1` | `[0, 1, 1, 1, 2]` | 2 |
| 3 | 1 | 1 | duplicate, skip | `[0, 1, 1, 1, 2]` | 2 |
| 4 | 2 | 1 | `nums[2] = 2` | `[0, 1, 2, 1, 2]` | 3 |

Return `3`; the first three elements are `[0, 1, 2]`.

## Complexity

- **Time:** O(n). The array is traversed once.
- **Space:** O(1). Only the indices `i` and `k` are used; the array is modified in-place.
