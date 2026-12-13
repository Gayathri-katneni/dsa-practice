# 44 - Search Insert Position

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a sorted array of distinct integers `nums` and a target value `target`, return the index of `target` if it is found. If it is not found, return the index where it would be inserted to keep the array sorted. The algorithm must run in O(log n) time.

## Approach

**Iterative binary search** with inclusive bounds `low` and `high`. It is the standard binary search with one change: when the target is missing, the function returns `low` rather than `-1`.

When the loop ends, `low` has moved past every element smaller than `target`, and `high` sits just below `low`. So `low` is the position of the first element greater than `target`, which is exactly where `target` belongs.

## Step-by-Step Logic

1. Set `low = 0` and `high = len(nums) - 1`.
2. While `low <= high`:
   1. Compute `mid = (low + high) // 2`.
   2. If `nums[mid] == target`, return `mid`.
   3. If `nums[mid] < target`, the answer lies to the right, so set `low = mid + 1`.
   4. Otherwise, the answer lies to the left, so set `high = mid - 1`.
3. When the loop exits, the target was not found. Return `low`, the insertion index.

## Example Walkthrough

Input: `nums = [1, 3, 5, 6]`, `target = 2`

| low | high | mid | nums[mid] | decision |
|-----|------|-----|-----------|----------|
| 0 | 3 | 1 | 3 | 3 > 2, so `high = 0` |
| 0 | 0 | 0 | 1 | 1 < 2, so `low = 1` |

Now `low > high`, so we return `low = 1`. Inserting `2` at index 1 gives `[1, 2, 3, 5, 6]`.

Input: `nums = [1, 3, 5, 6]`, `target = 5`

| low | high | mid | nums[mid] | decision |
|-----|------|-----|-----------|----------|
| 0 | 3 | 1 | 3 | 3 < 5, so `low = 2` |
| 2 | 3 | 2 | 5 | match, return `2` |

Input: `nums = [1, 3, 5, 6]`, `target = 7`: `low` keeps moving right until it reaches `4`, so the output is `4` (insert at the end).

## Complexity

- **Time:** O(log n). The search range halves on every iteration.
- **Space:** O(1). Only the `low`, `high` and `mid` integers are used.
