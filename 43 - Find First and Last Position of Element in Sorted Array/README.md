# 43 - Find First and Last Position of Element in Sorted Array

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array of integers `nums` sorted in non-decreasing order, find the starting and ending position of a given `target` value. Return `[-1, -1]` if `target` is not in the array.

## Approach

Run **binary search twice**: once to find the leftmost occurrence and once to find the rightmost. A helper `find_bound(is_first)` performs a standard binary search, but when `nums[mid] == target` it records `mid` as a candidate and keeps searching instead of returning:

- `is_first = True`: search left (`right = mid - 1`) to look for an earlier match.
- `is_first = False`: search right (`left = mid + 1`) to look for a later match.

## Step-by-Step Logic

1. `find_bound` starts with `left = 0`, `right = len(nums) - 1`, `bound_index = -1`.
2. While `left <= right`, compute `mid`:
   - `nums[mid] == target`: save `bound_index = mid`, then narrow toward the requested side.
   - `nums[mid] < target`: `left = mid + 1`.
   - `nums[mid] > target`: `right = mid - 1`.
3. Return `bound_index` (still `-1` if `target` was never found).
4. Compute `start = find_bound(True)`. If it is `-1`, return `[-1, -1]` (the second search is skipped).
5. Otherwise compute `end = find_bound(False)` and return `[start, end]`.

## Example Walkthrough

Input: `nums = [5, 7, 7, 8, 8, 10]`, `target = 8`

First bound (`is_first = True`):

| left | right | mid | nums[mid] | action |
|------|-------|-----|-----------|--------|
| 0 | 5 | 2 | 7 | < 8, `left = 3` |
| 3 | 5 | 4 | 8 | match, `bound = 4`, `right = 3` |
| 3 | 3 | 3 | 8 | match, `bound = 3`, `right = 2` |

The loop ends and `start = 3`.

Last bound (`is_first = False`):

| left | right | mid | nums[mid] | action |
|------|-------|-----|-----------|--------|
| 0 | 5 | 2 | 7 | < 8, `left = 3` |
| 3 | 5 | 4 | 8 | match, `bound = 4`, `left = 5` |
| 5 | 5 | 5 | 10 | > 8, `right = 4` |

The loop ends and `end = 4`.

Output: `[3, 4]`

## Complexity

- **Time:** O(log n). Two binary searches, each O(log n).
- **Space:** O(1). Only a few index variables are used.
