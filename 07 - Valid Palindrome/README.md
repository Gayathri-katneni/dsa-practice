# 07 - Valid Palindrome

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a string `s`, return `true` if it is a palindrome after converting all uppercase letters to lowercase and removing all non-alphanumeric characters. Otherwise return `false`.

## Approach

**Two pointers moving inward.** Rather than building a cleaned copy of the string, the solution keeps a `left` pointer at the start and a `right` pointer at the end. Each pointer skips characters that are not alphanumeric, and the two remaining characters are compared case-insensitively.

## Step-by-Step Logic

1. Set `left = 0` and `right = len(s) - 1`.
2. While `left < right`:
   1. Advance `left` while `s[left]` is not alphanumeric (`isalnum()`), staying within `left < right`.
   2. Move `right` backwards while `s[right]` is not alphanumeric, staying within `left < right`.
   3. If `s[left].lower() != s[right].lower()`, return `False`.
   4. Otherwise move both pointers inward (`left += 1`, `right -= 1`).
3. If the pointers meet or cross without a mismatch, return `True`.

An empty string or a string with only punctuation/spaces ends the loop with no mismatch and returns `True`.

## Example Walkthrough

Input: `s = "A b,A"` (characters at indices 0-4: `A`, space, `b`, `,`, `A`)

| left | right | after skipping | comparison | action |
|------|-------|----------------|------------|--------|
| 0 | 4 | 0 / 4 | `a == a` | move inward to 1 / 3 |
| 1 | 3 | 2 / 2 (space and `,` skipped) | `b == b` | move inward to 3 / 1 |

Now `left > right`, so the loop ends.

Output: `True`

Mismatch example: `s = "race a car"` compares `r`/`r`, `a`/`a`, `c`/`c`, then `e` with `a` (after skipping the space). They differ, so the output is `False`.

## Complexity

- **Time:** O(n). Each pointer moves across the string at most once.
- **Space:** O(1). Only two integer pointers are used; no cleaned copy is built.
