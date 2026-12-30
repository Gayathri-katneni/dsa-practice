# 46 - Sudoku Solver

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Write a program that solves a Sudoku puzzle by filling the empty cells. The board is a 9x9 grid of strings in which `'.'` marks an empty cell. A valid solution must satisfy all of these rules:

- Each digit `1-9` appears exactly once in every row.
- Each digit `1-9` appears exactly once in every column.
- Each digit `1-9` appears exactly once in each of the nine 3x3 sub-boxes.

The function modifies `board` in place and returns nothing.

## Approach

**Backtracking with constant-time conflict checks.** The solution keeps three lists of nine sets (`rows`, `cols`, `boxes`) recording which digits are already used in each row, column and 3x3 box. It also collects the coordinates of every empty cell into `empty_cells`.

A recursive function `backtrack(cell_idx)` fills the empty cells in order. At each cell it tries the digits `'1'` to `'9'`. A digit is placed only if it is missing from that cell's row set, column set and box set. If a placement leads to a dead end, the digit is removed again (the backtrack) and the next digit is tried.

The box index of a cell `(r, c)` is `(r // 3) * 3 + (c // 3)`, which numbers the boxes 0-8 from left to right, top to bottom.

## Step-by-Step Logic

1. Create `rows`, `cols` and `boxes`, each a list of 9 empty sets.
2. Scan all 81 cells. For a filled cell, add its digit to the matching row, column and box sets. For an empty cell, append `(r, c)` to `empty_cells`.
3. Call `backtrack(0)`.
4. In `backtrack(cell_idx)`:
   1. If `cell_idx == len(empty_cells)`, every empty cell is filled, so return `True`.
   2. Get `(r, c)` from `empty_cells[cell_idx]` and compute its `box_idx`.
   3. For each digit `'1'` to `'9'` that is not in `rows[r]`, `cols[c]` or `boxes[box_idx]`:
      - Write the digit into `board[r][c]` and add it to the three sets.
      - Recurse with `backtrack(cell_idx + 1)`. If it returns `True`, return `True` immediately and leave the board as it is.
      - Otherwise undo the move: set `board[r][c] = '.'` and remove the digit from the three sets.
   4. If no digit works, return `False`. The caller then tries its next digit.

## Example Walkthrough

Consider the first empty cell in the list, at `(r, c) = (0, 2)`. Suppose row 0 already holds `'5'` and `'3'`, column 2 is empty, and box 0 (`(0 // 3) * 3 + (2 // 3) = 0`) holds `'5'`, `'3'`, `'6'`, `'9'` and `'8'`.

- `'1'` is in none of the three sets, so it is placed. The solver moves on to `empty_cells[1]`.
- If every later cell can be completed, `backtrack` returns `True` all the way up and `'1'` stays.
- If some later cell has no valid digit, that call returns `False`. The solver sets `(0, 2)` back to `'.'`, removes `'1'` from the three sets, and tries `'2'`, and so on.

Digits `'3'`, `'5'`, `'6'`, `'8'` and `'9'` are skipped at this cell without any scan of the board, because the set lookups reject them.

(This is an illustration of the code's mechanics on a hypothetical partial board, not a specific puzzle from the problem statement.)

## Complexity

- **Time:** O(9^k) in the worst case, where `k` is the number of empty cells (at most 81). Each empty cell tries up to 9 digits. Pruning with the row, column and box sets cuts the search a lot in practice, and each validity check is O(1).
- **Space:** O(k) for the recursion stack and the `empty_cells` list. The three lists of sets hold at most 81 entries each, which is O(1) for a fixed 9x9 board.
