# 13 - Longest Repeating Character Replacement

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a string `s` of uppercase English letters and an integer `k`, you may choose any character of the string and change it to any other uppercase English letter, at most `k` times. Return the length of the longest substring containing the same letter you can get after performing these operations.

## Approach

Use a **sliding window** with a frequency map. A window is valid when the number of characters that must be replaced is at most `k`. That number is:

```
window_length - (count of the most frequent character in the window)
```

Keeping the most frequent character and replacing all others is the cheapest way to make the window uniform.

The solution tracks `max_freq`, the highest single-character count seen in any window so far. It is never decreased when the window shrinks. This is safe because the answer can only grow if a window finds a larger `max_freq`. A stale, too-large `max_freq` can never produce a longer wrong answer, because the window does not grow past its best valid size.

## Step-by-Step Logic

1. Initialise `count = {}`, `left = 0`, `max_freq = 0`, `max_length = 0`.
2. For each `right` index:
   - Increment `count[s[right]]` and update `max_freq` with it.
   - If `(right - left + 1) - max_freq > k`, the window needs too many replacements. Decrement `count[s[left]]` and move `left` forward by one. The window slides rather than shrinking repeatedly.
   - Update `max_length = max(max_length, right - left + 1)`.
3. Return `max_length`.

## Example Walkthrough

Input: `s = "AABABBA"`, `k = 1`

| right | char | counts after add | max_freq | window size - max_freq | action | window | max_length |
|-------|------|------------------|----------|------------------------|--------|--------|------------|
| 0 | A | A:1 | 1 | 0 | none | `A` | 1 |
| 1 | A | A:2 | 2 | 0 | none | `AA` | 2 |
| 2 | B | A:2 B:1 | 2 | 1 | none | `AAB` | 3 |
| 3 | A | A:3 B:1 | 3 | 1 | none | `AABA` | 4 |
| 4 | B | A:3 B:2 | 3 | 2 > 1 | drop `s[0]`=A, left=1 | `ABAB` | 4 |
| 5 | B | A:2 B:3 | 3 | 2 > 1 | drop `s[1]`=A, left=2 | `BABB` | 4 |
| 6 | A | A:2 B:3 | 3 | 2 > 1 | drop `s[2]`=B, left=3 | `ABBA` | 4 |

Output: `4`

## Complexity

- **Time:** O(n). `right` visits each character once, `left` only moves forward, and each step is O(1).
- **Space:** O(1). The map holds at most 26 uppercase letters.
