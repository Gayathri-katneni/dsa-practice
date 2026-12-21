# 39 - Find the Index of the First Occurrence in a String

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given two strings `haystack` and `needle`, return the index of the first occurrence of `needle` in `haystack`, or `-1` if `needle` is not part of `haystack`.

## Approach

**Brute-force sliding window with slice comparison.** Every start position in `haystack` where `needle` could still fit is tried. At each one, the slice of length `len(needle)` is compared with `needle`. The first match is returned.

## Step-by-Step Logic

1. Let `n = len(haystack)` and `m = len(needle)`.
2. Loop `i` from `0` to `n - m` inclusive (`range(n - m + 1)`). Later positions have fewer than `m` characters left, so they cannot match.
3. If `haystack[i : i + m] == needle`, return `i`.
4. If no position matched, return `-1`. This also happens when `needle` is longer than `haystack`, because the range is then empty.

## Example Walkthrough

Input: `haystack = "sadbutsad"`, `needle = "sad"`

- `n = 9`, `m = 3`, so `i` runs from 0 to 6.
- `i = 0`: slice `"sad"` equals `needle`, so return `0`.

Input: `haystack = "leetcode"`, `needle = "leeto"`

- `n = 7`, `m = 5`, so `i` runs from 0 to 2.
- `i = 0`: `"leetc"` is not `"leeto"`.
- `i = 1`: `"eetco"` is not `"leeto"`.
- `i = 2`: `"etcod"` is not `"leeto"`.
- No match, so return `-1`.

## Complexity

- **Time:** O((n - m + 1) * m), which is O(n * m) in the worst case. There are up to `n - m + 1` windows, and each comparison can take up to `m` character checks.
- **Space:** O(m). Each slice creates a temporary string of length `m`. No other extra storage is used.
