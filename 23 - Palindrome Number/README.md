# 23 - Palindrome Number

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer `x`, return `True` if `x` is a palindrome (it reads the same forward and backward), and `False` otherwise.

## Approach

The solution uses the **string reversal** technique. Negative numbers are rejected immediately; every other number is converted to a string and compared with its reverse (`str(x)[::-1]`).

## Step-by-Step Logic

1. If `x < 0`, return `False`. The leading `-` can never match a trailing digit, so a negative number is never a palindrome.
2. Convert `x` to a string with `str(x)`.
3. Reverse that string with the slice `[::-1]`.
4. Return whether the original string equals the reversed one.

## Example Walkthrough

Input: `x = 121`

- `x >= 0`, so we continue.
- `str(x) = "121"`, reversed is `"121"`.
- They are equal, so the output is `True`.

Input: `x = -121`

- `x < 0`, so we return `False` right away (as a string it would be `"-121"`, which reversed is `"121-"`).

Input: `x = 10`

- `str(x) = "10"`, reversed is `"01"`.
- They differ, so the output is `False`.

## Complexity

- **Time:** O(d), where `d` is the number of digits in `x` (O(log x)). Converting to a string, reversing it and comparing are each linear in the digit count.
- **Space:** O(d). The string form and its reversed copy each take space proportional to the number of digits. This solution does not use the follow-up approach of reversing the number mathematically, which would need O(1) extra space.
