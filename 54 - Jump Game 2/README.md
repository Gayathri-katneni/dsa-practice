# 54 - Jump Game 2

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given an integer array `nums`. You start at index `0`, and `nums[i]` is the maximum jump length from index `i`. Return the minimum number of jumps needed to reach the last index (`nums[n - 1]`).

## Approach

**Greedy, level-by-level (implicit BFS).** Treat each jump as a "level" covering a range of indices. Track:

- `current_end`: the last index reachable with the current number of `jumps`.
- `farthest`: the farthest index reachable from any index seen so far.

When the loop reaches `current_end`, the current jump's range is exhausted, so another jump must be taken. The best choice is the one that reaches `farthest`, so that becomes the new `current_end`.

## Step-by-Step Logic

1. Initialize `jumps = 0`, `current_end = 0`, `farthest = 0`.
2. Loop `i` from `0` to `len(nums) - 2`. The last index is excluded because there is no need to jump from it.
   1. Update `farthest = max(farthest, i + nums[i])`.
   2. If `i == current_end`, we have reached the boundary of the current jump:
      - `jumps += 1`
      - `current_end = farthest`
3. Return `jumps`.

## Example Walkthrough

Input: `nums = [2, 3, 1, 1, 4]`

| i | nums[i] | farthest | i == current_end? | jumps | current_end |
|---|---------|----------|-------------------|-------|-------------|
| 0 | 2 | 2 | yes | 1 | 2 |
| 1 | 3 | 4 | no | 1 | 2 |
| 2 | 1 | 4 | yes | 2 | 4 |
| 3 | 1 | 4 | no | 2 | 4 |

The loop ends after `i = 3`. Output: `2` (index 0 → index 1 → index 4).

## Complexity

- **Time:** O(n), a single pass over the array.
- **Space:** O(1), only three integer variables.

Note: the solution does not check reachability, so it relies on the input guaranteeing that the last index can be reached.
