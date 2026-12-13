# 32 - Merge Two Sorted Lists

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given the heads of two sorted singly linked lists, `list1` and `list2`. Merge them into one sorted list by splicing together the nodes of the two lists, and return the head of the merged list.

## Approach

**Iterative merge with a dummy head node.** A placeholder node (`dummy`) removes the special case of choosing the first node of the result. A `current` pointer tracks the tail of the merged list. At each step the smaller of the two front nodes is linked onto the tail, so the existing nodes are reused rather than copied.

## Step-by-Step Logic

1. Create `dummy = ListNode(0)` and set `current = dummy`.
2. While both `list1` and `list2` are non-empty:
   1. If `list1.val <= list2.val`, attach `list1` to `current.next` and advance `list1`.
   2. Otherwise attach `list2` to `current.next` and advance `list2`.
   3. Move `current` to the node just attached.
3. At most one list still has nodes. Since it is already sorted and all its values are at least as large as everything merged so far, attach the remainder: `current.next = list1 if list1 else list2`.
4. Return `dummy.next`, the real head of the merged list.

Using `<=` means that on ties the node from `list1` comes first, keeping the merge stable.

## Example Walkthrough

Input: `list1 = 1 -> 2 -> 4`, `list2 = 1 -> 3 -> 4`

| list1 | list2 | comparison | merged so far |
|-------|-------|------------|---------------|
| 1 | 1 | `1 <= 1`, take list1 | 1 |
| 2 | 1 | `2 > 1`, take list2 | 1 -> 1 |
| 2 | 3 | `2 <= 3`, take list1 | 1 -> 1 -> 2 |
| 4 | 3 | `4 > 3`, take list2 | 1 -> 1 -> 2 -> 3 |
| 4 | 4 | `4 <= 4`, take list1 | 1 -> 1 -> 2 -> 3 -> 4 |
| empty | 4 | loop ends, attach remaining `list2` | 1 -> 1 -> 2 -> 3 -> 4 -> 4 |

Output: `1 -> 1 -> 2 -> 3 -> 4 -> 4`

If both lists are empty, the loop is skipped, `current.next` is set to `list2` (None), and `dummy.next` is `None`.

## Complexity

- **Time:** O(m + n), where m and n are the lengths of the two lists. Each node is visited once.
- **Space:** O(1). Existing nodes are relinked; only the dummy node and a few pointers are allocated.
