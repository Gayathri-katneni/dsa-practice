# 56 - Permutations 2

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array `nums` that may contain duplicate numbers, return all unique permutations. The result may be in any order, but it must not contain the same permutation twice.

## Approach

**Backtracking over a sorted array, with a `used` array to skip duplicate branches.**

- `nums` is sorted first, so equal numbers sit next to each other.
- `used[i]` records whether `nums[i]` is already in the current `path`.
- To avoid duplicates, equal numbers are always placed in left-to-right order. A number may only be picked if the equal number just before it is already in the path. Otherwise the same permutation would be built twice, with the equal numbers swapped.

## Step-by-Step Logic

1. Sort `nums`, create `result = []` and `used = [False] * len(nums)`.
2. Call `backtrack([])`.
3. In `backtrack(path)`:
   1. If `len(path) == len(nums)`, append a copy `path[:]` to `result` and return.
   2. For each index `i` from `0` to `len(nums) - 1`:
      1. If `used[i]` is true, skip it, because it is already in the path.
      2. If `i > 0`, `nums[i] == nums[i - 1]` and `not used[i - 1]`, skip it. This is the duplicate check.
      3. Set `used[i] = True` and append `nums[i]` to `path`.
      4. Recurse.
      5. Pop from `path` and set `used[i] = False` to undo the choice.
4. Return `result`.

## Example Walkthrough

Input: `nums = [1, 1, 2]` (already sorted). Call the two ones `1a` (index 0) and `1b` (index 1).

| path | what happens |
|------|--------------|
| `[]` | pick `1a` (index 0) |
| `[1a]` | pick `1b`. Index 1 equals index 0, but `used[0]` is true, so it is allowed |
| `[1a, 1b]` | pick `2`, giving `[1, 1, 2]`, which is **recorded** |
| `[1a]` | pick `2`, giving `[1a, 2]` |
| `[1a, 2]` | `1b` is allowed because `used[0]` is true, giving `[1, 2, 1]`, which is **recorded** |
| `[]` | try index 1 (`1b`). It equals index 0 and `used[0]` is false, so it is **skipped**. This stops a second run of the same permutations |
| `[]` | pick `2` |
| `[2]` | pick `1a`, then `1b` is allowed because `used[0]` is true, giving `[2, 1, 1]`, which is **recorded**. At the `[2]` level, `1b` is skipped because `used[0]` is false |

Output: `[[1, 1, 2], [1, 2, 1], [2, 1, 1]]`

## Complexity

Let `n` be the length of `nums`.

- **Time:** O(n × n!) in the worst case, when all numbers are distinct. Each of up to `n!` permutations costs O(n) to copy, and the loop at each level scans `n` indices. Duplicates reduce the number of results and prune branches.
- **Space:** O(n) extra for the `used` array and the recursion stack and `path`, not counting the output, which holds up to `n!` permutations of length `n`.
