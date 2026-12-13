# 19 - Longest Palindromic Substring

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a string `s`, return the longest palindromic substring in `s`. A palindrome reads the same forwards and backwards. The solution returns `""` for an empty input.

## Approach

**Expand around center.** Every palindrome is mirrored around a center. That center is either a single character (odd length, like `"aba"`) or the gap between two characters (even length, like `"abba"`). The solution tries every possible center and expands outwards while the characters on both sides match. It keeps the best range found.

## Step-by-Step Logic

1. If `s` is empty, return `""`. Set `start = 0` and `end = 0`, the inclusive bounds of the best palindrome so far.
2. The helper `expand_around_center(left, right)` moves `left` down and `right` up while both are in bounds and `s[left] == s[right]`. It returns `right - left - 1`, the length of the palindrome found. The pointers stop one step past the palindrome, hence the `- 1`.
3. For each index `i`:
   1. `len1 = expand_around_center(i, i)` handles odd-length palindromes.
   2. `len2 = expand_around_center(i, i + 1)` handles even-length palindromes.
   3. `max_len = max(len1, len2)`.
   4. If `max_len > end - start`, update `start = i - (max_len - 1) // 2` and `end = i + max_len // 2`. These formulas place the window around the center for both odd and even lengths.
4. Return `s[start : end + 1]`.

Note that `end - start` is the best length minus 1. A later palindrome of the same length as the current best therefore replaces it, so the last one found wins ties.

## Example Walkthrough

Input: `s = "cbbd"`

| i | len1 (odd) | len2 (even) | max_len | start, end | best |
|---|-----------|-------------|---------|------------|------|
| 0 | 1 (`c`) | 0 (`c` vs `b`) | 1 | 0, 0 (`1 > 0` is true, so start = 0, end = 0) | `c` |
| 1 | 1 (`b`) | 2 (`bb`) | 2 | 1, 2 | `bb` |
| 2 | 1 (`b`) | 0 (`b` vs `d`) | 1 | no update (`1 > 1` is false) | `bb` |
| 3 | 1 (`d`) | 0 (out of bounds) | 1 | no update | `bb` |

At `i = 1`, `len2` expands from `(1, 2)`. `s[1] == s[2]` (`b == b`), so the pointers move to `(0, 3)`. `c != d`, so it stops and returns `3 - 0 - 1 = 2`. Then `start = 1 - (2 - 1) // 2 = 1` and `end = 1 + 2 // 2 = 2`.

Output: `"bb"`

For `s = "babad"` the code returns `"aba"`. `"bab"` is found first at `i = 1`, then `"aba"` at `i = 2` replaces it because it has the same length (see the tie note above). Both are valid answers.

## Complexity

- **Time:** O(n^2). There are 2n - 1 centers, and each expansion can take up to O(n) steps.
- **Space:** O(1) extra space. Only a few integer variables are used. The returned substring is not counted.
