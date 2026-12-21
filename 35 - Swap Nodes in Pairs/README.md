# 35 - Swap Nodes in Pairs

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given the head of a singly linked list, swap every two adjacent nodes and return the head of the modified list. The nodes themselves must be rearranged (their links changed), not just have their values swapped. If the list has an odd length, the last node stays where it is.

## Approach

**Iterative pointer rewiring with a dummy node.** A dummy node is placed before `head` so that swapping the first pair needs no special case. A pointer `current` always sits on the node just before the next pair to swap.

## Step-by-Step Logic

1. Create `dummy` with `dummy.next = head`, and set `current = dummy`.
2. While `current.next` and `current.next.next` both exist (a full pair is available):
   1. `first = current.next`, `second = current.next.next`.
   2. `first.next = second.next` (first now points past the pair).
   3. `second.next = first` (second now points back to first).
   4. `current.next = second` (the previous part of the list links to the new front of the pair).
   5. `current = first` (first is now the tail of the swapped pair, and sits just before the next pair).
3. Return `dummy.next`, the new head.

## Example Walkthrough

Input: `head = 1 -> 2 -> 3 -> 4`

- Start: `dummy -> 1 -> 2 -> 3 -> 4`, `current = dummy`.
- Iteration 1: `first = 1`, `second = 2`. `1.next = 3`, `2.next = 1`, `dummy.next = 2`. List: `dummy -> 2 -> 1 -> 3 -> 4`. `current = 1`.
- Iteration 2: `first = 3`, `second = 4`. `3.next = None`, `4.next = 3`, `1.next = 4`. List: `dummy -> 2 -> 1 -> 4 -> 3`. `current = 3`.
- `current.next` is `None`, so the loop stops.

Output: `2 -> 1 -> 4 -> 3`

Input: `head = 1 -> 2 -> 3` gives `2 -> 1 -> 3`. After the first swap, `current = 1` and `current.next.next` is `None`, so the lone node `3` is left alone.

## Complexity

- **Time:** O(n). Each node is visited once.
- **Space:** O(1). Only a dummy node and a few pointers are used.
