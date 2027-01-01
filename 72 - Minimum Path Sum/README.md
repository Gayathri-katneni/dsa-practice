# 72 - Minimum Path Sum

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an `m x n` grid filled with non-negative numbers, find a path from the top-left cell to the bottom-right cell that minimizes the sum of all numbers along the path. At each step you can only move down or right.

## Approach

**Dynamic programming done in place on the grid.** Each cell is overwritten with the minimum path sum needed to reach it from the top-left cell.

Because moves are only down or right, a cell can be reached only from the cell above or the cell to the left. So:

- First row cells can only be reached from the left.
- First column cells can only be reached from above.
- Any other cell costs its own value plus the smaller of the two neighbours' best sums.

## Step-by-Step Logic

1. Read `rows = len(grid)` and `cols = len(grid[0])`.
2. Fill the first column: for `r` from `1` to `rows - 1`, `grid[r][0] += grid[r - 1][0]`.
3. Fill the first row: for `c` from `1` to `cols - 1`, `grid[0][c] += grid[0][c - 1]`.
4. For every remaining cell, in row order: `grid[r][c] += min(grid[r - 1][c], grid[r][c - 1])`.
5. Return `grid[-1][-1]`, the minimum path sum to the bottom-right cell.

## Example Walkthrough

Input: `grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]`

After the first column (step 2): column 0 becomes `1, 2, 6`.
After the first row (step 3): row 0 becomes `1, 4, 5`.

Grid now:

```
1 4 5
2 5 1
6 2 1
```

Interior cells (step 4):

- `(1,1)`: `5 + min(4, 2) = 7`
- `(1,2)`: `1 + min(5, 7) = 6`
- `(2,1)`: `2 + min(7, 6) = 8`
- `(2,2)`: `1 + min(6, 8) = 7`

Return `grid[2][2] = 7`, which corresponds to the path `1 -> 3 -> 1 -> 1 -> 1`.

## Complexity

- **Time:** O(m * n). Every cell is visited once.
- **Space:** O(1) extra. The input grid is reused as the DP table, so the input is modified. Copy it first if the original must be preserved.
