# 01 - Two Sum

> This README was written by an AI assistant (Claude) based on the existing `solution.py`.

## Problem Description

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`. Each input is assumed to have exactly one solution, and the same element cannot be used twice.

## Approach

A **brute-force** search over all pairs. For every index `i`, the solution checks each later index `j > i` and returns as soon as `nums[i] + nums[j] == target`. Starting `j` at `i + 1` ensures an element is never paired with itself and that each pair is checked only once.

## Step-by-Step Logic

1. Loop `i` from `0` to `len(nums) - 1`.
2. For each `i`, loop `j` from `i + 1` to `len(nums) - 1`.
3. If `nums[i] + nums[j] == target`, return `[i, j]`.
4. If no pair matches, the function falls through and returns `None` (the problem guarantees a solution, so this is not expected).

## Example Walkthrough

Input: `nums = [3, 2, 4]`, `target = 6`

| i | j | nums[i] + nums[j] | result |
|---|---|-------------------|--------|
| 0 | 1 | 3 + 2 = 5 | no match |
| 0 | 2 | 3 + 4 = 7 | no match |
| 1 | 2 | 2 + 4 = 6 | match, return `[1, 2]` |

Output: `[1, 2]`

## Complexity

- **Time:** O(n^2). In the worst case every pair is checked, giving n(n-1)/2 comparisons.
- **Space:** O(1). Only the loop indices are used.

A hash map from value to index would bring time down to O(n) at the cost of O(n) extra space, but that is not what this solution does.
