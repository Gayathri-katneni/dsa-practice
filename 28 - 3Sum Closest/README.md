# 28 - 3Sum Closest

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums` and an integer `target`, find three integers in `nums` whose sum is closest to `target`, and return that sum. The solution assumes `nums` has at least three elements.

## Approach

Sort the array, then fix one number at a time and use two pointers (`left`, `right`) on the remaining part of the array to search for the best pair. Because the array is sorted, the sum tells us which pointer to move: a sum that is too small needs a larger number (move `left` right), and a sum that is too big needs a smaller number (move `right` left). Throughout, the solution tracks the sum seen so far that is nearest to `target`.

## Step-by-Step Logic

1. Sort `nums`.
2. Initialise `closest_sum` to the sum of the first three elements.
3. For each index `i` from `0` to `n - 3`:
   - If `nums[i]` equals `nums[i - 1]` (and `i > 0`), skip it to avoid repeating work.
   - Set `left = i + 1` and `right = n - 1`.
   - While `left < right`:
     - Compute `current_sum = nums[i] + nums[left] + nums[right]`.
     - If `current_sum == target`, return it immediately, since it cannot be beaten.
     - If `abs(current_sum - target) < abs(closest_sum - target)`, update `closest_sum`.
     - If `current_sum < target`, do `left += 1`; otherwise do `right -= 1`.
4. Return `closest_sum`.

## Example Walkthrough

Input: `nums = [-1, 2, 1, -4]`, `target = 1`

After sorting: `[-4, -1, 1, 2]`. Initial `closest_sum = -4 + -1 + 1 = -4`.

| i | left | right | current_sum | closest_sum after | move |
|---|------|-------|-------------|-------------------|------|
| 0 | 1 | 3 | -4 + -1 + 2 = -3 | -3 (distance 4 < 5) | sum < target: `left` -> 2 |
| 0 | 2 | 3 | -4 + 1 + 2 = -1 | -1 (distance 2 < 4) | sum < target: `left` -> 3, loop ends |
| 1 | 2 | 3 | -1 + 1 + 2 = 2 | 2 (distance 1 < 2) | sum > target: `right` -> 2, loop ends |

The loop for `i = 2` does not run (`i` only goes up to `n - 3 = 1`). Output: `2`.

## Complexity

- **Time:** O(n^2). Sorting costs O(n log n), and for each of the O(n) choices of `i` the two-pointer scan is O(n).
- **Space:** O(1) extra, apart from the space used by the sort (`nums` is sorted in place).
