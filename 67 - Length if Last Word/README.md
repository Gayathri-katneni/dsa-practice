# 67 - Length of Last Word

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a string `s` consisting of words and spaces, return the length of the last word in the string. A word is a maximal substring made up of non-space characters only.

## Approach

**Backward scan with two phases.** The last word is at the end of the string, but the string may have trailing spaces. So the solution starts at the last index and walks left:

1. Skip any trailing spaces.
2. Count characters until the next space (or the start of the string).

No splitting or extra string is created.

## Step-by-Step Logic

1. Set `length = 0` and `i = len(s) - 1`.
2. While `i >= 0` and `s[i] == ' '`, decrement `i` to skip trailing spaces.
3. While `i >= 0` and `s[i] != ' '`, increment `length` and decrement `i`.
4. Return `length`.

## Example Walkthrough

Input: `s = "fly me   to   the moon  "`

- Start at the last index. The two trailing spaces are skipped.
- Reading left from `n`, the loop counts `n`, `o`, `o`, `m`, so `length = 4`.
- It then reaches a space and stops.

Output: `4` (the last word is `"moon"`).

Input: `s = "Hello World"`: there are no trailing spaces. The loop counts `d`, `l`, `r`, `o`, `W` and stops at the space, so the output is `5`.

## Complexity

- **Time:** O(n). Each character is visited at most once.
- **Space:** O(1). Only `length` and `i` are used.
