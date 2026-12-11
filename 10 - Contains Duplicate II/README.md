# 10 - Contains Duplicate II

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums` and an integer `k`, return `True` if there are two **distinct indices** `i` and `j` such that `nums[i] == nums[j]` and `abs(i - j) <= k`. Otherwise return `False`.

## Approach

Use a **hash map** that stores, for each value, the **most recent index** where it appeared. When a value shows up again, the closest earlier occurrence is the last one we recorded, so checking only that index is enough. If even the closest earlier occurrence is more than `k` away, every older one is farther still.

## Step-by-Step Logic

1. Create an empty dictionary `seen` (value -> latest index).
2. Iterate with `for i, num in enumerate(nums)`:
   - If `num` is in `seen` and `i - seen[num] <= k`, return `True`.
   - Otherwise set `seen[num] = i`. This also refreshes the index when the earlier occurrence was too far away.
3. If the loop ends without a match, return `False`.

## Example Walkthrough

Input: `nums = [1, 2, 3, 1, 2, 3]`, `k = 2`

| i | num | `seen` before | check | `seen` after |
|---|-----|---------------|-------|--------------|
| 0 | 1 | `{}` | not seen | `{1: 0}` |
| 1 | 2 | `{1: 0}` | not seen | `{1: 0, 2: 1}` |
| 2 | 3 | `{1: 0, 2: 1}` | not seen | `{1: 0, 2: 1, 3: 2}` |
| 3 | 1 | `{1: 0, ...}` | `3 - 0 = 3 > 2` | `{1: 3, 2: 1, 3: 2}` |
| 4 | 2 | `{..., 2: 1, ...}` | `4 - 1 = 3 > 2` | `{1: 3, 2: 4, 3: 2}` |
| 5 | 3 | `{..., 3: 2}` | `5 - 2 = 3 > 2` | `{1: 3, 2: 4, 3: 5}` |

No pair is within distance 2, so the output is `False`.

Input: `nums = [1, 2, 3, 1]`, `k = 3`: at `i = 3`, `seen[1] = 0` and `3 - 0 = 3 <= 3`, so the output is `True`.

## Complexity

- **Time:** O(n). One pass, with O(1) average dictionary lookups and inserts.
- **Space:** O(n). In the worst case (all values distinct) the dictionary holds every element. This solution does not evict old entries, so it is not bounded by `k`.
