# 55 - Permutations

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array `nums` of distinct integers, return all possible permutations. The answer may be returned in any order.

## Approach

**Backtracking with a `used` array.** The solution builds a permutation one position at a time in `path`. A boolean list `used` (same length as `nums`) records which elements are already in `path`, so no element is picked twice. When `path` has `len(nums)` elements, a copy is saved to `result`.

## Step-by-Step Logic

1. Create `result = []` and `used = [False] * len(nums)`.
2. Call `backtrack([])`. Inside `backtrack(path)`:
   1. If `len(path) == len(nums)`, append a copy `path[:]` to `result` and return. The copy is needed because `path` keeps changing.
   2. For each index `i` from `0` to `len(nums) - 1`:
      1. If `used[i]` is true, skip it.
      2. Otherwise, set `used[i] = True` and append `nums[i]` to `path`.
      3. Recurse with `backtrack(path)`.
      4. Undo the choice: `path.pop()` and `used[i] = False`.
3. Return `result`.

## Example Walkthrough

Input: `nums = [1, 2, 3]`

- Pick `1`, then `2`, then `3`. `path = [1, 2, 3]` is full, so it is saved. Backtrack to `[1, 2]`, then to `[1]`.
- Pick `3` after `1`, then `2`. This saves `[1, 3, 2]`. Backtrack to `[]`.
- Pick `2` first, which gives `[2, 1, 3]` and `[2, 3, 1]`.
- Pick `3` first, which gives `[3, 1, 2]` and `[3, 2, 1]`.

Output: `[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]`

## Complexity

- **Time:** O(n · n!). There are n! permutations. Each one is built through a loop of n choices at each level and copied in O(n).
- **Space:** O(n) extra for `path`, `used` and the recursion depth, not counting the O(n · n!) output.
