# 03 - Best Time to Buy and Sell Stock

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given an array `prices` where `prices[i]` is the price of a given stock on the `i`-th day.

You want to maximize your profit by choosing a single day to buy one stock and choosing a different day **in the future** to sell it. Return the maximum profit you can achieve. If you cannot achieve any profit, return `0`.

## Approach

Make a **single pass** while tracking two values:

- `lowest`: the cheapest price seen so far (the best day to have bought).
- `maxProfit`: the best profit found so far.

Since you must sell after you buy, the best sale on any given day is that day's price minus the lowest price seen up to that day. Taking the maximum of this over all days gives the answer.

## Step-by-Step Logic

1. Initialize `lowest = prices[0]` and `maxProfit = 0`.
2. For each `price` in `prices`:
   - If `price < lowest`, update `lowest = price` (a cheaper buy day).
   - Compute `profit = price - lowest`.
   - If `profit > maxProfit`, update `maxProfit = profit`.
3. Return `maxProfit`. It stays `0` if prices never rise above an earlier low (for example when they only decrease).

## Example Walkthrough

Input: `prices = [7, 1, 5, 3, 6, 4]`

| price | lowest | profit | maxProfit |
|-------|--------|--------|-----------|
| 7 | 7 | 0 | 0 |
| 1 | 1 | 0 | 0 |
| 5 | 1 | 4 | 4 |
| 3 | 1 | 2 | 4 |
| 6 | 1 | 5 | 5 |
| 4 | 1 | 3 | 5 |

Output: `5` (buy at `1`, sell at `6`).

Input: `prices = [7, 6, 4, 3, 1]`: the price only falls, so `lowest` always equals the current price, every `profit` is `0`, and the output is `0`.

## Complexity

- **Time:** O(n). Each price is visited once.
- **Space:** O(1). Only two extra variables are used.
