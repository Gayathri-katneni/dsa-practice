# 05 - Majority Element

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array `nums` of size `n`, return the **majority element**: the element that appears more than `n / 2` times. The standard problem statement assumes a majority element always exists in the array.

## Approach

Use a **hash map (dictionary) of frequencies**. Count how many times each value occurs, then return the value whose count is strictly greater than half the array length.

## Step-by-Step Logic

1. Create an empty dictionary `count`.
2. For each `num` in `nums`, do `count[num] = count.get(num, 0) + 1`. `get` with a default of `0` handles the first time a value is seen.
3. Iterate over the keys of `count`. For each `num`, check `count[num] > len(nums) / 2`.
4. Return the first `num` that satisfies the check.

Because the check is *strictly greater* than `n / 2`, at most one value can pass it. If no majority element existed, the function would fall through and return `None`. The problem guarantees this does not happen.

## Example Walkthrough

Input: `nums = [2, 2, 1, 1, 1, 2, 2]` (`n = 7`, threshold `7 / 2 = 3.5`)

Counting pass:

| num | count after |
|-----|-------------|
| 2 | `{2: 1}` |
| 2 | `{2: 2}` |
| 1 | `{2: 2, 1: 1}` |
| 1 | `{2: 2, 1: 2}` |
| 1 | `{2: 2, 1: 3}` |
| 2 | `{2: 3, 1: 3}` |
| 2 | `{2: 4, 1: 3}` |

Checking pass:
- `2`: `4 > 3.5` is true, so return `2`.

Output: `2`

## Complexity

- **Time:** O(n). One pass to build the counts and at most one pass over the distinct values (at most `n`).
- **Space:** O(k), where `k` is the number of distinct values, which is O(n) in the worst case.
