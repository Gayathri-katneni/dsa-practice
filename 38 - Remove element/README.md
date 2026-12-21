# 38 - Remove Element

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums` and an integer `val`, remove all occurrences of `val` from `nums` **in-place**. The order of the remaining elements may be kept as is. Return `k`, the number of elements not equal to `val`. The first `k` positions of `nums` must hold those elements; what remains after index `k` does not matter.

## Approach

Use the **two-pointer (read/write)** technique:

- `i` scans every element (read pointer).
- `k` is the next write position, and also the count of kept elements.

Every element that is not `val` is copied forward to position `k`, overwriting elements that were removed or already copied.

## Step-by-Step Logic

1. Set `k = 0`.
2. For each index `i` from `0` to `len(nums) - 1`:
   - If `nums[i] != val`, write `nums[k] = nums[i]` and increment `k`.
   - If `nums[i] == val`, skip it.
3. Return `k`.

Because the write pointer never passes the read pointer, no unread element is overwritten.

## Example Walkthrough

Input: `nums = [3, 2, 2, 3]`, `val = 3`

| i | nums[i] | action | nums after | k after |
|---|---------|--------|------------|---------|
| 0 | 3 | equals `val`, skip | `[3, 2, 2, 3]` | 0 |
| 1 | 2 | `nums[0] = 2` | `[2, 2, 2, 3]` | 1 |
| 2 | 2 | `nums[1] = 2` | `[2, 2, 2, 3]` | 2 |
| 3 | 3 | equals `val`, skip | `[2, 2, 2, 3]` | 2 |

Return `2`; the first two elements are `[2, 2]`.

## Complexity

- **Time:** O(n). The array is traversed once.
- **Space:** O(1). Only the indices `i` and `k` are used; the array is modified in-place.
