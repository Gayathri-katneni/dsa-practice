# 48 - Combination Sum

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array of distinct integers `candidates` and a target integer `target`, return all unique combinations of `candidates` whose chosen numbers sum to `target`. The same number may be used an unlimited number of times. Combinations that differ only in order count as the same combination.

## Approach

**Backtracking over a sorted array.** The candidates are sorted first. The recursion then builds a combination one number at a time and tracks how much of the target is still `remain`.

Two details prevent duplicates and wasted work:

- **`start_idx` prevents permutations.** A recursive call may only pick candidates at index `start_idx` or later, so `[2, 3]` is generated but `[3, 2]` is not.
- **Passing `i` (not `i + 1`) allows reuse.** The recursive call starts at the same index, so a number can be picked again.
- **Early `break` prunes.** The array is sorted, so once `candidates[i] > remain`, every later candidate is too large as well and the loop stops.

## Step-by-Step Logic

1. Sort `candidates` and create the result list `res`.
2. Call `backtrack(target, [], 0)`.
3. In `backtrack(remain, combo, start_idx)`:
   1. If `remain == 0`, the combination sums to the target. Append a copy (`list(combo)`) to `res` and return.
   2. For each index `i` from `start_idx` to the end:
      1. If `candidates[i] > remain`, `break`.
      2. Append `candidates[i]` to `combo`.
      3. Recurse with `remain - candidates[i]` and the same start index `i`.
      4. Pop the last number from `combo` to undo the choice.
4. Return `res`.

## Example Walkthrough

Input: `candidates = [2, 3, 6, 7]`, `target = 7` (already sorted)

| combo | remain | what happens |
|-------|--------|--------------|
| `[]` | 7 | try `2` |
| `[2]` | 5 | try `2` |
| `[2, 2]` | 3 | try `2` |
| `[2, 2, 2]` | 1 | `2 > 1`, break, backtrack |
| `[2, 2]` | 3 | try `3`, giving `[2, 2, 3]` with `remain = 0`, so it is **recorded**. Then `6 > 3`, break |
| `[2]` | 5 | try `3`, giving `[2, 3]` with `remain = 2`. Every candidate from index 1 is greater than 2, so it is a dead end. Then `6 > 5`, break |
| `[]` | 7 | try `3`, giving `[3]` with `remain = 4`. `[3, 3]` leaves 1 and fails, and `6 > 4` breaks |
| `[]` | 7 | try `6`, giving `[6]` with `remain = 1`, a dead end |
| `[]` | 7 | try `7`, giving `[7]` with `remain = 0`, so it is **recorded** |

Output: `[[2, 2, 3], [7]]`

## Complexity

Let `N` be the number of candidates, `T` the target, and `M` the smallest candidate.

- **Time:** O(N^(T/M)) in the worst case. The recursion depth is at most `T/M`, and each level can branch into up to `N` choices. Pruning with `break` reduces the real work, but this is the usual upper bound. Copying each valid combination adds a further factor of the combination length.
- **Space:** O(T/M) for the recursion stack and the `combo` list, not counting the output list `res`.
