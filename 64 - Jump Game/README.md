# 64 - Jump Game

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums`, you start at the first index. Each element `nums[i]` is the maximum jump length from position `i`. Return `true` if you can reach the last index, otherwise return `false`.

## Approach

A **greedy** scan. Instead of exploring every possible jump, track `max_reach`, the farthest index reachable so far from any position already visited. If the scan arrives at an index beyond `max_reach`, that index is unreachable and so is the end.

## Step-by-Step Logic

1. Set `max_reach = 0`.
2. For each index `i` with value `jump`:
   1. If `i > max_reach`, we are stuck before this index, so return `False`.
   2. Update `max_reach = max(max_reach, i + jump)`.
   3. If `max_reach >= len(nums) - 1`, the last index is reachable, so return `True`.
3. If the loop finishes without returning, return `True`. This only happens for inputs where the early check never triggered, such as a single-element array.

## Example Walkthrough

Input: `nums = [2, 3, 1, 1, 4]`

| i | jump | max_reach before | max_reach after | decision |
|---|------|------------------|-----------------|----------|
| 0 | 2 | 0 | 2 | 2 < 4, continue |
| 1 | 3 | 2 | 4 | 4 >= 4, return `True` |

Output: `True`

Input: `nums = [3, 2, 1, 0, 4]`

| i | jump | max_reach before | max_reach after | decision |
|---|------|------------------|-----------------|----------|
| 0 | 3 | 0 | 3 | continue |
| 1 | 2 | 3 | 3 | continue |
| 2 | 1 | 3 | 3 | continue |
| 3 | 0 | 3 | 3 | continue |
| 4 | 4 | 3 | - | `4 > 3`, return `False` |

Output: `False`. Every path ends at index 3, whose jump length is 0.

## Complexity

- **Time:** O(n). The array is scanned once.
- **Space:** O(1). Only `max_reach` and the loop variables are stored.
