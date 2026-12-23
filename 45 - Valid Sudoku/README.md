# 45 - Valid Sudoku

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a 9x9 Sudoku `board` (a list of lists of strings, where empty cells are `"."`), determine whether the filled cells are valid. Only the filled cells need to be checked, and each of the following must contain no repeated digit:

- every row,
- every column,
- every one of the nine 3x3 sub-boxes.

The board is not required to be solvable; the check only looks at the digits already placed.

## Approach

Single pass over the board with **hash sets**. One set per row, per column and per 3x3 box records the digits seen so far. If a digit is already in any of the three sets for its cell, the board is invalid.

## Step-by-Step Logic

1. Create `rows`, `cols` and `boxes`, each a list of 9 empty sets.
2. Loop over every cell `(r, c)` in row-major order.
3. If `board[r][c] == "."`, skip it.
4. Compute the box index with `box_idx = (r // 3) * 3 + (c // 3)`. This numbers the boxes 0-8, left to right, then top to bottom.
5. If the digit is already in `rows[r]`, `cols[c]` or `boxes[box_idx]`, return `False`.
6. Otherwise add the digit to all three sets.
7. If the loop finishes with no conflict, return `True`.

## Example Walkthrough

Consider the cell at `r = 4, c = 7`:

- `box_idx = (4 // 3) * 3 + (7 // 3) = 1 * 3 + 2 = 5`, the middle-right box.
- If the digit is `"5"` and `"5"` is already in `rows[4]`, the function returns `False` immediately, because that row has a duplicate.
- Likewise, if `"5"` was seen earlier in column 7 or in box 5, it returns `False`.
- If none of the three sets contain `"5"`, it is added to `rows[4]`, `cols[7]` and `boxes[5]`, and the scan moves on.

A board where no cell triggers a conflict returns `True`.

## Complexity

- **Time:** O(1). The board is always 9x9, so there are 81 cells with O(1) set operations each. (In general O(n^2) for an n x n board.)
- **Space:** O(1). There are 27 sets holding at most 9 digits each, which is 81 stored entries at most. (In general O(n^2).)
