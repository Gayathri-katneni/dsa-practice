# 47 - Count and Say

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

The count-and-say sequence is defined by:

- `countAndSay(1) = "1"`
- `countAndSay(n)` is the run-length description of `countAndSay(n - 1)`: split the previous string into groups of identical consecutive digits, then for each group write the group's length followed by its digit.

Given `n`, return the `n`-th term of the sequence as a string.

## Approach

**Iterative simulation with run-length encoding.** Start from `"1"` and apply the "say what you see" transformation `n - 1` times, scanning each string with two pointers to find runs of equal digits.

## Step-by-Step Logic

1. Set `current_str = "1"`.
2. Repeat `n - 1` times:
   1. Start with an empty list `next_parts` and `i = 0`.
   2. While `i < len(current_str)`, set `j = i` and advance `j` while `current_str[j] == current_str[i]`. The run is `current_str[i:j]`.
   3. Append `str(j - i)` (the count) and `current_str[i]` (the digit) to `next_parts`.
   4. Move `i = j` to the start of the next run.
   5. Set `current_str = "".join(next_parts)`.
3. Return `current_str`.

## Example Walkthrough

Input: `n = 4`

- Start: `"1"`
- Iteration 1: one `1` -> `"11"`
- Iteration 2: two `1`s -> `"21"`
- Iteration 3: one `2`, one `1` -> `"1211"`
- Return `"1211"`.

For `n = 1` the loop runs zero times and `"1"` is returned.

## Complexity

- **Time:** O(L_1 + L_2 + ... + L_n), where `L_k` is the length of the k-th term. Each iteration scans the previous string once, and the strings grow roughly geometrically, so the total is dominated by the last terms.
- **Space:** O(L_n). Only the current string and the parts list for the next string are kept, and both are on the order of the term length.
