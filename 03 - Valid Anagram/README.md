# 03 - Valid Anagram

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given two strings `s` and `t`, return `True` if `t` is an anagram of `s`, and `False` otherwise. An anagram is a string formed by rearranging the letters of another string, using every original letter exactly once.

## Approach

Two strings are anagrams exactly when they contain the same characters with the same frequencies. The solution builds a **frequency map** (dict) for each string and compares the two maps.

## Step-by-Step Logic

1. Create two empty dicts, `countS` and `countT`.
2. For each character `ch` in `s`, do `countS[ch] = countS.get(ch, 0) + 1`.
3. For each character `ch` in `t`, do `countT[ch] = countT.get(ch, 0) + 1`.
4. Return `countS == countT`. Dict equality ignores insertion order and compares keys and counts.

Strings of different lengths automatically produce different maps, so no separate length check is needed.

## Example Walkthrough

Input: `s = "anagram"`, `t = "nagaram"`

- `countS = {'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1}`
- `countT = {'n': 1, 'a': 3, 'g': 1, 'r': 1, 'm': 1}`

The maps hold the same keys and counts, so the output is `True`.

Input: `s = "rat"`, `t = "car"`

- `countS = {'r': 1, 'a': 1, 't': 1}`
- `countT = {'c': 1, 'a': 1, 'r': 1}`

`'t'` and `'c'` appear in only one map, so the output is `False`.

## Complexity

- **Time:** O(n + m), where n = `len(s)` and m = `len(t)`. Each string is scanned once and the final dict comparison is bounded by the number of distinct characters.
- **Space:** O(k), where k is the number of distinct characters across both strings. This is at most O(n + m), and O(1) if the alphabet is fixed (for example 26 lowercase letters).
