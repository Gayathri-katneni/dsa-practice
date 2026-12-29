# 57 - Rotate Image

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given an `n x n` 2D matrix representing an image. Rotate the image by 90 degrees clockwise. The rotation must be done in place, so the input matrix is modified directly and nothing is returned.

## Approach

**Transpose, then reverse each row.** A 90-degree clockwise rotation is the same as flipping the matrix over its main diagonal (transpose) and then mirroring each row left to right. Both steps swap elements within the same matrix, so no second matrix is needed.

## Step-by-Step Logic

1. Let `n = len(matrix)`.
2. Transpose in place. For each `i` in `0..n-1` and each `j` in `i+1..n-1`, swap `matrix[i][j]` with `matrix[j][i]`. Starting `j` at `i + 1` swaps each pair only once and leaves the diagonal alone.
3. For each `row` in `matrix`, call `row.reverse()`.

## Example Walkthrough

Input: `matrix = [[1,2,3],[4,5,6],[7,8,9]]`

After the transpose:

```
[[1,4,7],
 [2,5,8],
 [3,6,9]]
```

After reversing each row:

```
[[7,4,1],
 [8,5,2],
 [9,6,3]]
```

This is the original matrix rotated 90 degrees clockwise.

## Complexity

- **Time:** O(n²). Each of the n² cells is touched a constant number of times.
- **Space:** O(1). Only swaps are used, with no extra matrix.
