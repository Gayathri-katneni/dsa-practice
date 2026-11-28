# 06 - Move Zeroes

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums`, move all `0`s to the end of it while maintaining the relative order of the non-zero elements. The array must be modified **in-place**; nothing is returned (see the `:rtype: None` note in `Solution.py`).

## Approach

Use the **two-pointer (read/write)** technique:

- `right` scans every element of the array.
- `left` marks the position where the next non-zero element should be placed.

Invariant: everything before `left` is a non-zero element in its original relative order, and everything between `left` and `right` is zero. Swapping a non-zero element at `right` with the element at `left` extends the non-zero prefix while pushing zeros toward the end.

## Step-by-Step Logic

1. Set `left = 0`.
2. For each index `right` from `0` to `len(nums) - 1`:
   - If `nums[right] != 0`, swap `nums[left]` and `nums[right]`, then increment `left`.
   - If `nums[right] == 0`, do nothing (`right` just advances).
3. When the loop ends, all non-zero values are at the front in their original order and all zeros are at the back.

## Example Walkthrough

Input: `nums = [0, 1, 0, 3, 12]`

| right | nums[right] | action | nums after | left after |
|-------|-------------|--------|------------|------------|
| 0 | 0 | skip | `[0, 1, 0, 3, 12]` | 0 |
| 1 | 1 | swap with index 0 | `[1, 0, 0, 3, 12]` | 1 |
| 2 | 0 | skip | `[1, 0, 0, 3, 12]` | 1 |
| 3 | 3 | swap with index 1 | `[1, 3, 0, 0, 12]` | 2 |
| 4 | 12 | swap with index 2 | `[1, 3, 12, 0, 0]` | 3 |

Result: `nums = [1, 3, 12, 0, 0]`

## Complexity

- **Time:** O(n). The array is traversed once, and each swap is O(1).
- **Space:** O(1). Only the `left` and `right` indices are used; the array is modified in-place.
