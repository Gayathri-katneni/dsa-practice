# 29 - Letter Combinations of a Phone Number

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given a string of digits from `2` to `9`, return all possible letter combinations the number could represent, using the telephone keypad mapping (e.g. `2` → `abc`, `7` → `pqrs`). If the input is empty, return an empty list.

## Approach

**Backtracking.** A dictionary `phone_map` maps each digit to its letters. The recursion handles one digit per level: at level `index` it tries every letter of `digits[index]`, appends it to the current `path`, and recurses to the next digit. When every digit has been used, `path` is a full combination.

## Step-by-Step Logic

1. If `digits` is empty, return `[]` immediately.
2. Define `phone_map` (`'2': 'abc'`, `'3': 'def'`, ..., `'9': 'wxyz'`) and an empty `result` list.
3. `backtrack(index, path)`:
   - **Base case:** if `index == len(digits)`, append `path` to `result` and return.
   - Otherwise look up the letters for `digits[index]` and, for each letter, call `backtrack(index + 1, path + letter)`.
4. Start with `backtrack(0, "")` and return `result`.

Letters are tried in keypad order, so results come out in lexicographic order of the choices.

## Example Walkthrough

Input: `digits = "23"`

```
""
├─ "a"  (digit 2)
│  ├─ "ad"  record
│  ├─ "ae"  record
│  └─ "af"  record
├─ "b"
│  ├─ "bd", "be", "bf"  record
└─ "c"
   ├─ "cd", "ce", "cf"  record
```

Output: `["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]`

## Complexity

Let `n = len(digits)` and let each digit map to at most 4 letters.

- **Time:** O(4ⁿ · n). There are up to 4ⁿ combinations, and each one is built by string concatenation of length up to `n`.
- **Space:** O(n) for the recursion depth (and the `path` string), not counting the output list, which holds up to 4ⁿ strings of length `n`.
