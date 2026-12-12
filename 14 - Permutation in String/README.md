# 14 - Permutation in String

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given two strings `s1` and `s2`, return `True` if `s2` contains a permutation of `s1`, or `False` otherwise. In other words, return `True` if some substring of `s2` is an rearrangement of the characters of `s1`.

The solution indexes counts with `ord(c) - ord('a')`, so it assumes both strings contain only lowercase English letters.

## Approach

A substring of `s2` is a permutation of `s1` exactly when it has the same length as `s1` and the same character counts. So the solution uses a **fixed-size sliding window** of length `len(s1)` over `s2` and compares two 26-element frequency arrays: one for `s1` and one for the current window.

## Step-by-Step Logic

1. Let `n1 = len(s1)` and `n2 = len(s2)`. If `n1 > n2`, no window fits, so return `False`.
2. Create `s1_counts` and `s2_counts`, each `[0] * 26`.
3. For the first `n1` positions, count `s1[i]` into `s1_counts` and `s2[i]` into `s2_counts`. `s2_counts` now describes the first window.
4. If `s1_counts == s2_counts`, return `True`.
5. For each `i` from `n1` to `n2 - 1`, slide the window one step right:
   - add `s2[i]` (the character entering the window),
   - subtract `s2[i - n1]` (the character leaving the window),
   - if the arrays are equal, return `True`.
6. If no window matched, return `False`.

## Example Walkthrough

Input: `s1 = "ab"`, `s2 = "eidbaooo"` (`n1 = 2`)

`s1_counts` has `a = 1, b = 1`.

| window (positions) | substring | counts match `s1`? |
|---|---|---|
| 0-1 (initial) | `ei` | no |
| 1-2 (add `d`, remove `e`) | `id` | no |
| 2-3 (add `b`, remove `i`) | `db` | no |
| 3-4 (add `a`, remove `d`) | `ba` | yes (`a = 1, b = 1`) |

The window `ba` is a permutation of `ab`, so the function returns `True`.

## Time Complexity

**O(n1 + n2)**. Building the initial counts takes O(n1), and the slide runs O(n2 - n1) steps. Each step does O(1) updates plus a comparison of two arrays of fixed length 26, which is O(26) = O(1).

## Space Complexity

**O(1)**. Two arrays of 26 integers regardless of input size.
