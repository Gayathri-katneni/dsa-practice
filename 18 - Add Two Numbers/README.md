# 18 - Add Two Numbers

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given two non-empty singly linked lists, `l1` and `l2`, each representing a non-negative integer. The digits are stored in **reverse order** (the head is the ones digit), and each node holds a single digit. Add the two numbers and return the sum as a linked list in the same format.

## Approach

Simulate grade-school addition. Because digits are stored least-significant first, walking both lists from the head processes the ones digit first, then the tens digit, and so on, which is the order in which carries propagate. A **dummy head node** simplifies building the result list, and a `carry` variable holds the overflow between digits.

## Step-by-Step Logic

1. Create `dummy_head = ListNode(0)`, set `current = dummy_head`, and set `carry = 0`.
2. Loop `while l1 or l2 or carry`. This keeps going while either list has nodes left, and also handles a final leftover carry.
3. In each iteration:
   - `val1 = l1.val` if `l1` exists, else `0`; likewise `val2` for `l2`.
   - `total_sum = val1 + val2 + carry`.
   - `carry = total_sum // 10`.
   - Append a new node with value `total_sum % 10` to `current.next`, and move `current` onto it.
   - Advance `l1` and `l2` if they are not `None`.
4. Return `dummy_head.next`, which skips the placeholder node.

Note: `ListNode` is provided by the judge environment; its definition appears only as a comment in `Solution.py`.

## Example Walkthrough

Input: `l1 = [2, 4, 3]` (342), `l2 = [5, 6, 4]` (465)

| step | val1 | val2 | carry in | total | digit appended | carry out |
|---|---|---|---|---|---|---|
| 1 | 2 | 5 | 0 | 7 | 7 | 0 |
| 2 | 4 | 6 | 0 | 10 | 0 | 1 |
| 3 | 3 | 4 | 1 | 8 | 8 | 0 |

Both lists are exhausted and `carry = 0`, so the loop ends. The result is `[7, 0, 8]`, which represents 807 = 342 + 465.

If a carry remains after both lists end (for example `[9, 9]` + `[1]`), the `or carry` condition runs one more iteration and appends the extra digit: `[0, 0, 1]`.

## Time Complexity

**O(max(m, n))**, where `m` and `n` are the lengths of the two lists. Each node is visited once, plus at most one extra iteration for a final carry.

## Space Complexity

**O(max(m, n))** for the output list, which has at most `max(m, n) + 1` nodes. Beyond the output, only O(1) extra variables are used.
