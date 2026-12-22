# 41 - Next Permutation

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array of integers `nums`, rearrange it **in place** into the next lexicographically greater permutation. If no greater permutation exists (the array is in descending order), rearrange it into the lowest possible order, which is ascending order. The function returns nothing and modifies `nums` directly.

## Approach

**Find the rightmost "ascent", swap, then reverse the tail.**

- The suffix after the pivot is in non-increasing order, so it is already the largest arrangement of those values. To get the next permutation, the pivot (the element just before the suffix) must be replaced with the next larger value from the suffix.
- After that swap, the suffix is still non-increasing, so reversing it makes it the smallest arrangement. That gives the smallest permutation that is larger than the original.
- If there is no pivot, the whole array is descending, and reversing it yields the lowest order.

## Step-by-Step Logic

1. Let `n = len(nums)` and start `i = n - 2`.
2. Move `i` left while `nums[i] >= nums[i + 1]`. This finds the pivot, the first index from the right with `nums[i] < nums[i + 1]`. If `i` reaches `-1`, there is no pivot.
3. If `i >= 0`:
   1. Start `j = n - 1` and move `j` left while `nums[j] <= nums[i]`. This finds the rightmost element strictly greater than the pivot.
   2. Swap `nums[i]` and `nums[j]`.
4. Reverse the subarray from `i + 1` to the end with two pointers (`left = i + 1`, `right = n - 1`). When there is no pivot, `i + 1 = 0`, so the whole array is reversed.

## Example Walkthrough

Input: `nums = [1, 3, 5, 4, 2]`

1. Find the pivot: `i = 3` (`4 >= 2`), `i = 2` (`5 >= 4`), `i = 1` (`3 < 5`, stop). The pivot is `nums[1] = 3`.
2. Find `j`: from the right, `2 <= 3` so move left; `4 > 3`, so `j = 3`.
3. Swap `nums[1]` and `nums[3]`: `[1, 4, 5, 3, 2]`.
4. Reverse from index 2 to the end: `[5, 3, 2]` becomes `[2, 3, 5]`.

Result: `[1, 4, 2, 3, 5]`.

Input: `nums = [3, 2, 1]`: every element is `>=` its right neighbor, so `i = -1` and no swap happens. Reversing the whole array gives `[1, 2, 3]`.

Input: `nums = [1, 2, 3]`: the pivot is `i = 1` (`2 < 3`) and `j = 2`. Swapping gives `[1, 3, 2]`, and reversing the one-element tail changes nothing.

## Complexity

- **Time:** O(n). The pivot scan, the `j` scan and the reversal are each a single pass.
- **Space:** O(1). The rearrangement is done in place with a few index variables.
