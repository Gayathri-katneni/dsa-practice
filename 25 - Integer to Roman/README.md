# 25 - Integer to Roman

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer `num`, convert it to a Roman numeral. Roman numerals use the symbols `I`(1), `V`(5), `X`(10), `L`(50), `C`(100), `D`(500) and `M`(1000), and use subtractive forms such as `IV`(4), `IX`(9), `XL`(40), `XC`(90), `CD`(400) and `CM`(900).

## Approach

A **greedy** algorithm over a fixed table of value/symbol pairs ordered from largest to smallest. The table includes the six subtractive forms as entries of their own, so no special-case logic is needed.

## Step-by-Step Logic

1. Define `value_symbols` as `(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')`.
2. Iterate through the pairs from largest to smallest. If `num` is already `0`, break early.
3. For each pair, `count, num = divmod(num, value)` gives how many times the symbol is used and the remainder.
4. Append `symbol * count` to a list.
5. Join the list into the final string.

## Example Walkthrough

Input: `num = 1994`

- `1000 / M`: count 1, remainder 994 -> `M`
- `900 / CM`: count 1, remainder 94 -> `CM`
- `500`, `400`, `100`: count 0 each
- `90 / XC`: count 1, remainder 4 -> `XC`
- `50`, `40`, `10`, `9`, `5`: count 0 each
- `4 / IV`: count 1, remainder 0 -> `IV`
- Next iteration `num == 0`, so the loop breaks.
- Joined result: `MCMXCIV`.

Input: `num = 58`

- `50 / L`: count 1, remainder 8 -> `L`
- `5 / V`: count 1, remainder 3 -> `V`
- `1 / I`: count 3, remainder 0 -> `III`
- Result: `LVIII`.

## Complexity

- **Time:** O(1). The table has a fixed 13 entries and the output length is bounded by the largest supported input, so the work does not grow with a variable input size. (In general it is proportional to the length of the output numeral.)
- **Space:** O(1). The table and the list of pieces have bounded size.
