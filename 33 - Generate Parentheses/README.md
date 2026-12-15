# 33 - Generate Parentheses

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given `n` pairs of parentheses, generate all combinations of well-formed (balanced) parentheses strings.

## Approach

**Backtracking.** Build the string one character at a time, only ever adding a character if the string can still be completed into a valid one. Two counters track how many `(` and `)` have been placed. Invalid prefixes are never explored, so no filtering is needed afterward.

## Step-by-Step Logic

`backtrack(current_string, open_count, close_count)`:

1. **Base case:** if `len(current_string) == 2 * n`, the string is complete (and valid by construction), so append it to `result` and return.
2. **Add `(`** if `open_count < n`: we may open a new parenthesis as long as we haven't used all `n`.
3. **Add `)`** if `close_count < open_count`: we may close only when there is an unmatched `(` to close.
4. Start with `backtrack("", 0, 0)` and return `result`.

Because `(` is tried before `)`, results are produced in a deterministic order.

## Example Walkthrough

Input: `n = 2`

```
""
└─ "("            (open=1, close=0)
   ├─ "(("        (open=2, close=0)  -> only ")" allowed
   │  └─ "(()"    -> only ")" allowed
   │     └─ "(())"  length 4, record
   └─ "()"        (open=1, close=1)  -> only "(" allowed
      └─ "()("    -> only ")" allowed
         └─ "()()"  length 4, record
```

Output: `["(())", "()()"]`

Note that from `""` the `)` branch is never taken (`close_count < open_count` is `0 < 0`, false), and at `"(("` the `(` branch is blocked because `open_count == n`.

## Complexity

- **Time:** O(4ⁿ / √n), proportional to the n-th Catalan number times the O(n) cost of building each string. Every explored prefix leads to at least one valid result.
- **Space:** O(n) for the recursion depth (the string has length at most `2n`), not counting the output list. Strings are rebuilt via concatenation at each step, so each frame holds a string of up to O(n) length.
