# 15 - Product of Array Except Self

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `nums`, return an array `answer` such that `answer[i]` is the product of all the elements of `nums` except `nums[i]`. The standard problem asks for an O(n) solution that does **not** use division.

## Approach

Use **prefix and postfix (suffix) products**. For index `i`, the product of everything except `nums[i]` is:

```
(product of nums[0..i-1]) * (product of nums[i+1..n-1])
```

The solution computes the left part in one forward pass and the right part in one backward pass. It stores both in the single result array `res`, so no extra arrays are needed beyond the output.

## Step-by-Step Logic

1. Initialise `res = [1] * len(nums)`.
2. **Forward pass** with `prefix = 1`. For `i` from `0` to `n - 1`:
   - Set `res[i] = prefix` (product of all elements to the left of `i`).
   - Update `prefix *= nums[i]`.
3. **Backward pass** with `postfix = 1`. For `i` from `n - 1` down to `0`:
   - Multiply `res[i] *= postfix` (product of all elements to the right of `i`).
   - Update `postfix *= nums[i]`.
4. Return `res`.

Each value is updated *before* `nums[i]` is folded into the running product, so `nums[i]` itself is never included.

## Example Walkthrough

Input: `nums = [1, 2, 3, 4]`

Forward pass:

| i | `res[i] = prefix` | `prefix` after |
|---|-------------------|----------------|
| 0 | 1 | 1 |
| 1 | 1 | 2 |
| 2 | 2 | 6 |
| 3 | 6 | 24 |

`res = [1, 1, 2, 6]`

Backward pass:

| i | `res[i] *= postfix` | `postfix` after |
|---|---------------------|-----------------|
| 3 | 6 * 1 = 6 | 4 |
| 2 | 2 * 4 = 8 | 12 |
| 1 | 1 * 12 = 12 | 24 |
| 0 | 1 * 24 = 24 | 24 |

Output: `[24, 12, 8, 6]`

## Complexity

- **Time:** O(n). Two linear passes.
- **Space:** O(1) extra space, not counting the output array `res`. Only the scalars `prefix` and `postfix` are used beyond it.
