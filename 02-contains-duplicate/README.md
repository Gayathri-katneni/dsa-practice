# 02 - Contains Duplicate

> This README was written by an AI assistant (Claude) based on the existing `solution.py`.

## Problem Description

Given an integer array `nums`, return `True` if any value appears at least twice in the array, and `False` if every element is distinct.

## Approach

Use a **hash map** (a Python dict named `seen`) to remember the values already visited. Looking up a key is O(1) on average, so each element can be checked against everything before it without a nested loop.

The solution stores each value as a key, with its index as the stored value. Only the keys matter for the check; the index is never read.

## Step-by-Step Logic

1. Create an empty dict `seen`.
2. Loop over each index `i` of `nums`:
   - If `nums[i]` is already a key in `seen`, that value occurred earlier, so return `True`.
   - Otherwise record it with `seen[nums[i]] = i`.
3. If the loop finishes without finding a repeat, return `False`.

## Example Walkthrough

Input: `nums = [1, 2, 3, 1]`

| i | nums[i] | in `seen`? | `seen` after |
|---|---------|------------|--------------|
| 0 | 1 | no | `{1: 0}` |
| 1 | 2 | no | `{1: 0, 2: 1}` |
| 2 | 3 | no | `{1: 0, 2: 1, 3: 2}` |
| 3 | 1 | yes | return `True` |

Output: `True`

Input: `nums = [1, 2, 3, 4]`: no value is ever found in `seen`, the loop ends, and the output is `False`.

## Complexity

- **Time:** O(n). Each element is visited once, with an O(1) average dict lookup and insert.
- **Space:** O(n). In the worst case (all elements distinct) every value is stored in `seen`.
