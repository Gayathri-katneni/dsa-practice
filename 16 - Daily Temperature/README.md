# 16 - Daily Temperature

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array of integers `temperatures` representing daily temperatures, return an array `answer` such that `answer[i]` is the number of days you have to wait after day `i` to get a warmer temperature. If there is no future day with a warmer temperature, `answer[i] = 0`.

## Approach

Use a **monotonic decreasing stack** of indices. The stack holds the indices of days that are still waiting for a warmer day; their temperatures are in non-increasing order from bottom to top. When a warmer temperature arrives, it resolves every colder day on top of the stack.

## Step-by-Step Logic

1. Let `n = len(temperatures)`. Create `answer = [0] * n` (days with no warmer future day stay `0`) and an empty `stack`.
2. For each day `i` with temperature `t`:
   - While the stack is non-empty and the temperature at the index on top is **strictly less than** `t`:
     - Pop `prev_index` from the stack.
     - Set `answer[prev_index] = i - prev_index`.
   - Push `i` onto the stack.
3. Indices left on the stack at the end never found a warmer day, so their answers remain `0`.
4. Return `answer`.

## Example Walkthrough

Input: `temperatures = [73, 74, 75, 71, 69, 72, 76, 73]`

| i | t | pops (index -> answer) | stack after (indices) |
|---|---|------------------------|-----------------------|
| 0 | 73 | none | `[0]` |
| 1 | 74 | 0 -> 1 | `[1]` |
| 2 | 75 | 1 -> 1 | `[2]` |
| 3 | 71 | none | `[2, 3]` |
| 4 | 69 | none | `[2, 3, 4]` |
| 5 | 72 | 4 -> 1, 3 -> 2 | `[2, 5]` |
| 6 | 76 | 5 -> 1, 2 -> 4 | `[6]` |
| 7 | 73 | none | `[6, 7]` |

Indices `6` and `7` remain on the stack, so their answers stay `0`.

Output: `[1, 1, 4, 2, 1, 1, 0, 0]`

## Complexity

- **Time:** O(n). Each index is pushed once and popped at most once, so the nested `while` loop does O(n) total work.
- **Space:** O(n). In the worst case (for example strictly decreasing temperatures) every index is on the stack, in addition to the O(n) `answer` array.
