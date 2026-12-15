# 27 - 3Sum

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums`, return all unique triplets `[nums[i], nums[j], nums[k]]` such that `i`, `j` and `k` are distinct indices and `nums[i] + nums[j] + nums[k] == 0`. The result must not contain duplicate triplets.

## Approach

**Sort + two pointers.** After sorting, fix the first element `nums[i]` and look for a pair in the remainder of the array that sums to `-nums[i]`. Because the remainder is sorted, a pair can be found with two pointers moving inward instead of a nested loop. Sorting also places equal values next to each other, which makes skipping duplicates easy.

## Step-by-Step Logic

1. Sort `nums` in place and create an empty `result`.
2. Loop `i` from `0` to `n - 3`:
   1. If `nums[i] == nums[i - 1]` (and `i > 0`), skip it. This value was already used as the first element, so repeating it would produce duplicate triplets.
   2. **Early exit:** if the three smallest values from `i` onward (`nums[i] + nums[i+1] + nums[i+2]`) are already `> 0`, no later `i` can work, so `break`.
   3. **Skip:** if `nums[i]` plus the two largest values (`nums[n-2] + nums[n-1]`) is `< 0`, this `i` is too small to ever reach zero, so `continue`.
   4. Set `left = i + 1`, `right = n - 1`, and while `left < right`:
      - Compute `current_sum = nums[i] + nums[left] + nums[right]`.
      - If `0`: record the triplet, advance `left` past equal values and move `right` back past equal values (to avoid duplicates), then move both pointers inward once more.
      - If `< 0`: the sum is too small, so `left += 1`.
      - If `> 0`: the sum is too large, so `right -= 1`.
3. Return `result`.

## Example Walkthrough

Input: `nums = [-1, 0, 1, 2, -1, -4]`

Sorted: `[-4, -1, -1, 0, 1, 2]`

| i | nums[i] | what happens |
|---|---------|--------------|
| 0 | -4 | Smallest-three sum is `-6` (not `> 0`). `-4 + 1 + 2 = -1 < 0`, so this `i` is skipped. |
| 1 | -1 | `left = 2`, `right = 5`: `-1 + -1 + 2 = 0`, so record `[-1, -1, 2]`. Then `left = 3`, `right = 4`: `-1 + 0 + 1 = 0`, so record `[-1, 0, 1]`. Pointers cross, so stop. |
| 2 | -1 | Equal to `nums[1]`, so skipped as a duplicate. |
| 3 | 0 | `0 + 1 + 2 = 3 > 0`, so `break`. |

Output: `[[-1, -1, 2], [-1, 0, 1]]`

## Complexity

- **Time:** O(n²). Sorting costs O(n log n), and for each `i` the two-pointer scan is O(n). The early-exit checks only prune work and don't change the worst case.
- **Space:** O(1) extra, ignoring the output list (and the sort's internal space, which depends on the implementation). Sorting is done in place.
