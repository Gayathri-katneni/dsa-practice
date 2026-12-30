# 71 - Unique Paths

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

A robot starts at the top-left corner of an `m x n` grid and wants to reach the bottom-right corner. At each step it can move only **down** or **right**. Given the integers `m` (rows) and `n` (columns), return the number of unique paths the robot can take.

## Approach

**Dynamic programming with a single row.** The number of ways to reach a cell equals the ways to reach the cell above it plus the ways to reach the cell to its left. The solution keeps only one row of the grid and updates it in place, one grid row at a time.

- `row[j]` starts as the count for the first grid row. Every cell there has exactly one path (all moves go right), so `row = [1] * n`.
- Before an update, `row[j]` still holds the value for the cell above. `row[j - 1]` has already been updated and holds the value for the cell to the left. So `row[j] += row[j - 1]` gives "above + left".
- The first column is always 1 (only down moves), so `row[0]` never changes and the inner loop starts at `j = 1`.

## Step-by-Step Logic

1. Create `row = [1] * n`, the path counts for the first grid row.
2. Repeat `m - 1` times, once for each remaining grid row:
   1. For `j` from `1` to `n - 1`, do `row[j] += row[j - 1]`.
3. Return `row[-1]`, the count for the bottom-right cell.

## Example Walkthrough

Input: `m = 3`, `n = 7`

| Step | `row` |
|------|-------|
| Initial (grid row 1) | `[1, 1, 1, 1, 1, 1, 1]` |
| After loop 1 (grid row 2) | `[1, 2, 3, 4, 5, 6, 7]` |
| After loop 2 (grid row 3) | `[1, 3, 6, 10, 15, 21, 28]` |

The last element is `28`, so the output is `28`.

Input: `m = 1`, `n = n`: the outer loop runs zero times, so `row[-1] = 1`. A single row has only one path.

## Complexity

- **Time:** O(m * n). The inner loop runs `n - 1` times for each of the `m - 1` outer iterations.
- **Space:** O(n). Only one row of `n` integers is stored, not the whole grid.
