# 30 - 4Sum

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums` and an integer `target`, return all unique quadruplets `[nums[a], nums[b], nums[c], nums[d]]` made of four distinct indices whose values sum to `target`. The result must not contain duplicate quadruplets.

## Approach

**Sort + two fixed pointers + two-pointer scan.** After sorting, the first two numbers are fixed with nested loops (`i`, `j`), and the remaining two are found with a `left`/`right` pointer sweep over the rest of the array. Sorting makes duplicate skipping easy and enables early pruning with the smallest/largest possible sums.

## Step-by-Step Logic

1. Sort `nums`; set `n = len(nums)` and `results = []`.
2. Loop `i` from `0` to `n - 4`:
   - Skip if `nums[i] == nums[i - 1]` (duplicate first value).
   - **Prune:** if the smallest possible sum with `i` (`nums[i] + nums[i+1] + nums[i+2] + nums[i+3]`) is `> target`, `break` (later `i` only get larger).
   - **Prune:** if the largest possible sum with `i` (`nums[i] + nums[n-3] + nums[n-2] + nums[n-1]`) is `< target`, `continue`.
3. Loop `j` from `i + 1` to `n - 3`:
   - Skip if `j > i + 1` and `nums[j] == nums[j - 1]`.
   - Same two prunings, using `nums[i] + nums[j]` plus the next two smallest / two largest values.
4. Set `left = j + 1`, `right = n - 1` and loop while `left < right`:
   - If the sum equals `target`: record the quadruplet, move both pointers inward, then skip over repeated values on each side.
   - If the sum is `< target`: `left += 1`.
   - Otherwise: `right -= 1`.
5. Return `results`.

## Example Walkthrough

Input: `nums = [1, 0, -1, 0, -2, 2]`, `target = 0`

Sorted: `[-2, -1, 0, 0, 1, 2]`

- `i = 0` (`-2`):
  - `j = 1` (`-1`): `left = 2, right = 5` → sum `-1` (< 0) → `left = 3` → sum `-1` → `left = 4` → sum `0` → **record `[-2, -1, 1, 2]`**; pointers cross.
  - `j = 2` (`0`): `left = 3, right = 5` → sum `0` → **record `[-2, 0, 0, 2]`**; pointers meet.
  - `j = 3` (`0`): duplicate of previous `j`, skipped.
- `i = 1` (`-1`):
  - `j = 2` (`0`): `left = 3, right = 5` → sum `1` (> 0) → `right = 4` → sum `0` → **record `[-1, 0, 0, 1]`**.
  - `j = 3` (`0`): duplicate, skipped.
- `i = 2` (`0`): smallest possible sum `0 + 0 + 1 + 2 = 3 > 0` → `break`.

Output: `[[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]`

## Complexity

- **Time:** O(n³). Sorting costs O(n log n); the two nested loops with an O(n) two-pointer scan dominate. The pruning checks do not change the worst case.
- **Space:** O(1) extra beyond the output list (sorting is done in place on `nums`; Python's sort may use O(n) auxiliary space internally).
