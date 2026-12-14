# 11 - Longest Substring Without Repeating Characters

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a string `s`, find the length of the longest substring that contains no repeating characters.

## Approach

Use a **sliding window** with a dictionary. The window `[left, right]` always holds distinct characters. The dictionary `char_index` records the most recent index at which each character was seen, so when a duplicate appears the left edge can jump straight past its previous occurrence instead of shrinking one step at a time.

## Step-by-Step Logic

1. Initialise `char_index = {}`, `max_len = 0`, `left = 0`.
2. For each `right` from `0` to `len(s) - 1`:
   - If `s[right]` is in `char_index` **and** its stored index is `>= left`, the character is already inside the current window. Move `left` to `char_index[s[right]] + 1`.
   - Record `char_index[s[right]] = right`.
   - Update `max_len = max(max_len, right - left + 1)`.
3. Return `max_len`.

The `>= left` check matters: a character whose last index is before `left` is no longer in the window, so it must not move `left` backwards.

## Example Walkthrough

Input: `s = "abba"`

| right | char | in window? | left | window | max_len |
|-------|------|------------|------|--------|---------|
| 0 | `a` | no | 0 | `a` | 1 |
| 1 | `b` | no | 0 | `ab` | 2 |
| 2 | `b` | yes (index 1 >= 0) | 2 | `b` | 2 |
| 3 | `a` | last index 0 < left 2, so no | 2 | `ba` | 2 |

Output: `2`

At `right = 3`, `a` is in the dictionary, but its stored index (0) is left of the window. Without the `>= left` check, `left` would wrongly move back to 1.

## Complexity

- **Time:** O(n). `right` visits each character once, and dictionary operations are O(1) on average.
- **Space:** O(min(n, k)), where k is the size of the character set. The dictionary holds at most one entry per distinct character.
