# 53 - Wildcard Matching

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an input string `s` and a pattern `p`, return `True` if the pattern matches the **entire** string, otherwise `False`. In the pattern, `?` matches any single character and `*` matches any sequence of characters, including the empty sequence.

## Approach

**Two pointers with greedy backtracking to the most recent `*`.**

- Walk through `s` and `p` together, advancing both while characters match (or the pattern has `?`).
- When a `*` is seen, remember where it is (`star_idx`) and which position in `s` it is currently matching from (`s_tmp_idx`). First assume it matches an empty sequence.
- On a later mismatch, go back to the last `*` and let it absorb one more character of `s`. Only the most recent `*` needs to be remembered, because an earlier `*` can always stretch to cover whatever the later one would need.

## Step-by-Step Logic

1. Set `s_idx = p_idx = 0`, `star_idx = -1` and `s_tmp_idx = -1`.
2. While `s_idx < len(s)`:
   1. If `p[p_idx]` is `?` or equals `s[s_idx]`, advance both pointers.
   2. Else if `p[p_idx]` is `*`, record `star_idx = p_idx` and `s_tmp_idx = s_idx`, then advance only `p_idx` (the `*` matches empty for now).
   3. Else if a `*` was seen earlier (`star_idx != -1`), backtrack: set `p_idx = star_idx + 1`, increment `s_tmp_idx`, and set `s_idx = s_tmp_idx`. The `*` now covers one more character of `s`.
   4. Else return `False`.
3. After `s` is consumed, skip any remaining `*` characters in `p`.
4. Return `True` only if `p_idx == len(p)`, which means the whole pattern was used.

## Example Walkthrough

Input: `s = "adceb"`, `p = "*a*b"`

1. `p[0]` is `*`: `star_idx = 0`, `s_tmp_idx = 0`, `p_idx = 1`.
2. `s[0] = 'a'` matches `p[1] = 'a'`: `s_idx = 1`, `p_idx = 2`.
3. `p[2]` is `*`: `star_idx = 2`, `s_tmp_idx = 1`, `p_idx = 3`.
4. `s[1] = 'd'` does not match `p[3] = 'b'`, so backtrack: `p_idx = 3`, `s_tmp_idx = 2`, `s_idx = 2`. The same happens for `'c'` (`s_idx = 3`) and `'e'` (`s_idx = 4`).
5. `s[4] = 'b'` matches `p[3] = 'b'`: `s_idx = 5`, `p_idx = 4`.
6. `s` is consumed and `p_idx == len(p) == 4`, so the result is `True`.

Input: `s = "acdcb"`, `p = "a*c?b"`

1. `a` matches `a`. The `*` at `p[1]` is recorded (`star_idx = 1`, `s_tmp_idx = 1`) and `p_idx = 2`.
2. `s[1] = 'c'` matches `p[2] = 'c'`, and `?` matches `s[2] = 'd'`. Now `s[3] = 'c'` does not match `p[4] = 'b'`.
3. Backtrack: `p_idx = 2`, `s_idx = 2`. `'d'` does not match `'c'`, so backtrack again to `s_idx = 3`.
4. `s[3] = 'c'` matches `p[2]`, and `?` matches `s[4] = 'b'`. Now `s_idx = 5` and `p_idx = 4`.
5. `s` is consumed, but `p_idx = 4` while `len(p) = 5`. The final `b` in the pattern is unmatched, so the result is `False`.

## Complexity

- **Time:** O(n * m) in the worst case, where `n = len(s)` and `m = len(p)`, because each backtrack to the `*` can re-scan part of the pattern. Typical inputs are close to linear.
- **Space:** O(1). Only a few index variables are used, with no DP table.
