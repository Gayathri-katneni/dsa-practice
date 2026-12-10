# 26 - Longest Common Prefix

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Write a function that finds the longest common prefix string among an array of strings `strs`. If there is no common prefix, return an empty string `""`.

## Approach

Use **vertical scanning**: compare strings column by column. For each index `i`, take the character at position `i` of the first string and check that every other string has the same character at `i`. The first column where any string disagrees (or runs out of characters) marks the end of the common prefix.

## Step-by-Step Logic

1. If `strs` is empty, return `""`.
2. For each index `i` in `range(len(strs[0]))`:
   - Let `char = strs[0][i]`.
   - For every other string in `strs[1:]`:
     - If `i == len(string)` (that string is too short) or `string[i] != char`, return `strs[0][:i]`, the prefix matched so far.
3. If the loop finishes, the whole first string is a prefix of every other string, so return `strs[0]`.

## Example Walkthrough

Input: `strs = ["flower", "flow", "flight"]`

| i | char (from `"flower"`) | check | result |
|---|------------------------|-------|--------|
| 0 | `f` | `"flow"[0]` = `f`, `"flight"[0]` = `f` | all match |
| 1 | `l` | `"flow"[1]` = `l`, `"flight"[1]` = `l` | all match |
| 2 | `o` | `"flow"[2]` = `o`, `"flight"[2]` = `i` | mismatch, return `strs[0][:2]` |

Output: `"fl"`

Input: `strs = ["ab", "a"]`: at `i = 1`, `i == len("a")`, so the function returns `strs[0][:1]` = `"a"`.

## Complexity

- **Time:** O(S), where S is the total number of characters across all strings. In the worst case every character is compared once. It is also bounded by O(n * m), where n is the number of strings and m is the length of the first string.
- **Space:** O(1) extra space. Only loop variables are used; the returned slice is the output.
