# 22 - String to Integer

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Implement `myAtoi(s)`, which converts a string to a 32-bit signed integer. Leading whitespace is ignored, an optional `+` or `-` sign is read, then digits are read until a non-digit character or the end of the string. If no digits are read the result is `0`. If the value falls outside the 32-bit signed range `[-2^31, 2^31 - 1]`, it is clamped to that range.

## Approach

A single **linear scan** with manual digit accumulation. The string is trimmed on the left, the sign is detected, digits are accumulated as `num = num * 10 + digit`, and the final value is clamped to the 32-bit range once at the end.

## Step-by-Step Logic

1. `s = s.lstrip()` removes leading whitespace. If the string is now empty, return `0`.
2. Set `sign = 1` and `i = 0`. If `s[0]` is `-`, set `sign = -1` and `i = 1`; if it is `+`, just set `i = 1`.
3. While `i < len(s)` and `s[i]` is a digit, update `num = num * 10 + int(s[i])` and advance `i`. The loop stops at the first non-digit character.
4. Multiply by `sign`.
5. Clamp: if `num < -2^31` return `-2^31`; if `num > 2^31 - 1` return `2^31 - 1`; otherwise return `num`.

Python integers have arbitrary precision, so `num` cannot overflow during accumulation; clamping only needs to happen at the end.

## Example Walkthrough

Input: `s = "   -42"`

- After `lstrip()`: `"-42"`. `s[0] == '-'`, so `sign = -1`, `i = 1`.
- Read `4`: `num = 4`. Read `2`: `num = 42`. End of string.
- `num *= sign` gives `-42`, which is within range, so the output is `-42`.

Input: `s = "4193 with words"`

- No sign, `i = 0`. Digits `4, 1, 9, 3` give `num = 4193`.
- The space stops the loop, so the output is `4193`.

Input: `s = "words and 987"`

- `s[0] = 'w'` is not a sign and not a digit, so the loop does not run, `num = 0`, and the output is `0`.

Input: `s = "-91283472332"`

- `sign = -1`, `num = 91283472332`, so `num` becomes `-91283472332`.
- This is less than `-2^31`, so the output is `-2147483648`.

## Complexity

- **Time:** O(n), where `n` is the length of `s`. The string is scanned at most once (`lstrip` is also linear).
- **Space:** O(n) in the worst case, because `lstrip()` creates a new string; apart from that only a constant number of variables are used (the integer `num` grows with the number of digits but is clamped at the end).
