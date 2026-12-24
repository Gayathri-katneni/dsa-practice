# 50 - First Missing Positive

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an unsorted integer array `nums`, return the smallest positive integer that is not present in it. The algorithm should run in O(n) time and use O(1) auxiliary space.

## Approach

**Cyclic sort (index as hash).** With `n` numbers, the answer must be in the range `1..n+1`. If the array holds every value `1..n`, the answer is `n + 1`. Otherwise some value in `1..n` is missing.

So the array itself is used as a lookup table. Value `v` (where `1 <= v <= n`) is moved to index `v - 1`. After that, the first index `i` where `nums[i] != i + 1` shows that `i + 1` is the smallest missing positive.

Values that are `<= 0`, `> n`, or duplicates cannot be placed and are ignored.

## Step-by-Step Logic

1. Let `n = len(nums)`.
2. **Placement pass.** For each index `i`, loop while `1 <= nums[i] <= n` and `nums[nums[i] - 1] != nums[i]`:
   1. Compute `correct_idx = nums[i] - 1`.
   2. Swap `nums[i]` with `nums[correct_idx]`. This puts one value in its final place.
   
   The second condition stops the loop when the target slot already holds the same value, which handles duplicates and avoids an infinite loop.
3. **Scan pass.** For each index `i`, if `nums[i] != i + 1`, return `i + 1`.
4. If every position is correct, return `n + 1`.

## Example Walkthrough

Input: `nums = [3, 4, -1, 1]`, `n = 4`

Placement pass:

| i | array before | action | array after |
|---|--------------|--------|-------------|
| 0 | `[3, 4, -1, 1]` | `3` belongs at index 2, swap with `-1` | `[-1, 4, 3, 1]` |
| 0 | `[-1, 4, 3, 1]` | `-1` is out of range, stop | unchanged |
| 1 | `[-1, 4, 3, 1]` | `4` belongs at index 3, swap with `1` | `[-1, 1, 3, 4]` |
| 1 | `[-1, 1, 3, 4]` | `1` belongs at index 0, swap with `-1` | `[1, -1, 3, 4]` |
| 1 | `[1, -1, 3, 4]` | `-1` is out of range, stop | unchanged |
| 2 | `[1, -1, 3, 4]` | `3` is already at index 2 | unchanged |
| 3 | `[1, -1, 3, 4]` | `4` is already at index 3 | unchanged |

Scan pass: index 0 holds `1` (correct). Index 1 holds `-1` but should hold `2`, so the function returns `2`.

## Complexity

- **Time:** O(n). The `while` loop is nested in the `for` loop, but each swap puts one value into its final position, so there are at most `n` swaps in total. The scan pass is O(n).
- **Space:** O(1) extra space. The array is rearranged in place, so the input `nums` is modified.
