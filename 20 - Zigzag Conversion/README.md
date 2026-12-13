# 20 - Zigzag Conversion

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

The string `s` is written in a zigzag pattern on `numRows` rows. The characters go down the rows, then diagonally back up, and repeat. The result is read row by row. Return the string you get by reading the rows from top to bottom, each from left to right.

For example, `"PAYPALISHIRING"` on 3 rows looks like this:

```
P   A   H   N
A P L S I I G
Y   I   R
```

and the answer is `"PAHNAPLSIIGYIR"`.

## Approach

**Simulate the row each character lands on.** Instead of building the 2D grid, the solution keeps one string per row. It walks through `s` once and appends each character to the current row. The current row moves down until it reaches the last row, then moves up until it reaches row 0, and so on. The answer is the rows joined in order.

## Step-by-Step Logic

1. If `numRows == 1` or `numRows >= len(s)`, the zigzag cannot change the order, so return `s` unchanged.
2. Create `rows = [""] * numRows`. Set `current_row = 0` and `direction = 1` (moving down).
3. For each `char` in `s`:
   1. Append `char` to `rows[current_row]`.
   2. If `current_row == 0`, set `direction = 1`. If `current_row == numRows - 1`, set `direction = -1`. These bounce the walk at the top and bottom.
   3. Add `direction` to `current_row`.
4. Return `"".join(rows)`.

## Example Walkthrough

Input: `s = "PAYPALISHIRING"`, `numRows = 3`

The row visited by each character is `0, 1, 2, 1, 0, 1, 2, 1, 0, 1, 2, 1, 0, 1`:

| char | P | A | Y | P | A | L | I | S | H | I | R | I | N | G |
|------|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| row  | 0 | 1 | 2 | 1 | 0 | 1 | 2 | 1 | 0 | 1 | 2 | 1 | 0 | 1 |

Final rows:

- `rows[0] = "PAHN"`
- `rows[1] = "APLSIIG"`
- `rows[2] = "YIR"`

Output: `"PAHNAPLSIIGYIR"`

I ran the solution and confirmed it returns this output. With `numRows = 4` it returns `"PINALSIGYAHRPI"`.

## Complexity

- **Time:** O(n), where n is `len(s)`. Each character is visited once. Appending to a row string can copy it in some Python implementations, but the usual cost is linear overall.
- **Space:** O(n) for the row strings and the joined result.
