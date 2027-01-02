# 58 - Group Anagram

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array of strings `strs`, group the anagrams together. Two strings are anagrams if one can be rearranged into the other. The groups may be returned in any order.

## Approach

**Hash map keyed by letter-frequency counts.** Anagrams contain exactly the same letters the same number of times, so they have the same count of each letter. For each string, the solution builds a 26-slot count array (one slot per letter `a`-`z`), turns it into a tuple so it can be a dictionary key, and appends the string to the list stored under that key. Sorting each string is not needed.

The code assumes lowercase English letters, because it indexes with `ord(char) - ord('a')`. Note that `Solution.py` uses `defaultdict` without importing it. LeetCode provides it automatically, but running the file on its own would need `from collections import defaultdict`.

## Step-by-Step Logic

1. Create `anagram_map = defaultdict(list)`.
2. For each string `s` in `strs`:
   1. Create `count = [0] * 26`.
   2. For each `char` in `s`, increment `count[ord(char) - ord('a')]`.
   3. Convert `count` to a tuple and append `s` to `anagram_map[tuple(count)]`.
3. Return `list(anagram_map.values())`, which is one list per group.

## Example Walkthrough

Input: `strs = ["eat", "tea", "tan", "ate", "nat", "bat"]`

| string | key (letters with non-zero counts) | map after this step |
|--------|------------------------------------|---------------------|
| `eat` | a:1, e:1, t:1 | `{aet: [eat]}` |
| `tea` | a:1, e:1, t:1 | `{aet: [eat, tea]}` |
| `tan` | a:1, n:1, t:1 | `{aet: [eat, tea], ant: [tan]}` |
| `ate` | a:1, e:1, t:1 | `{aet: [eat, tea, ate], ant: [tan]}` |
| `nat` | a:1, n:1, t:1 | `{aet: [eat, tea, ate], ant: [tan, nat]}` |
| `bat` | a:1, b:1, t:1 | `{..., abt: [bat]}` |

The real keys are full 26-length tuples. The table lists only the non-zero letters for readability.

Output: `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`

## Complexity

Let `n` be the number of strings and `k` the length of the longest string.

- **Time:** O(n × k). Each string is scanned once to count its letters. Building and hashing the 26-length tuple is O(26), a constant.
- **Space:** O(n × k) for the map, which stores every input string, plus O(26) per distinct key.
