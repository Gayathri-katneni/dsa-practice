# 65 - Merge Intervals

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals and return an array of non-overlapping intervals that cover all the input intervals.

## Approach

**Sort, then sweep.** After sorting by start value, any interval that overlaps the previously merged one must start no later than that interval's end. So one pass is enough: either extend the last merged interval or begin a new one.

## Step-by-Step Logic

1. Sort `intervals` in place by start value (`x[0]`).
2. Create an empty list `merged`.
3. For each `interval` in sorted order:
   1. If `merged` is empty, or the last merged interval ends before this one starts (`merged[-1][1] < interval[0]`), there is no overlap, so append `interval`.
   2. Otherwise they overlap (or touch, since equal values do not satisfy `<`). Extend the last interval: `merged[-1][1] = max(merged[-1][1], interval[1])`. The `max` handles an interval fully contained in the previous one.
4. Return `merged`.

## Example Walkthrough

Input: `intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]` (already sorted by start)

| interval | merged before | check | merged after |
|----------|---------------|-------|--------------|
| [1, 3] | [] | empty, append | [[1, 3]] |
| [2, 6] | [[1, 3]] | 3 < 2 is false, so extend end to max(3, 6) = 6 | [[1, 6]] |
| [8, 10] | [[1, 6]] | 6 < 8, append | [[1, 6], [8, 10]] |
| [15, 18] | [[1, 6], [8, 10]] | 10 < 15, append | [[1, 6], [8, 10], [15, 18]] |

Output: `[[1, 6], [8, 10], [15, 18]]`

## Complexity

- **Time:** O(n log n), dominated by the sort. The sweep itself is O(n).
- **Space:** O(n) for the `merged` output list (plus the sort's auxiliary space). The merged intervals reuse the input interval lists, which the solution mutates.
