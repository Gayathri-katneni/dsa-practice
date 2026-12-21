# 31 - Remove Nth Node From End of the List

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given the `head` of a singly linked list and an integer `n`, remove the `n`-th node from the end of the list and return the head of the modified list.

## Approach

Use a dummy node and two pointers (`fast` and `slow`) in a single pass. Move `fast` ahead by `n + 1` steps so that there is a gap of `n` nodes between `fast` and `slow`. Then advance both together until `fast` falls off the end of the list. At that point `slow` sits right before the node to delete, so it can be unlinked with `slow.next = slow.next.next`.

The dummy node placed before `head` means the case where the head itself is removed needs no special handling.

## Step-by-Step Logic

1. Create `dummy = ListNode(0)` and set `dummy.next = head`.
2. Set both `fast` and `slow` to `dummy`.
3. Advance `fast` by `n + 1` steps (`for _ in range(n + 1)`).
4. While `fast` is not `None`, advance both `fast` and `slow` by one node.
5. `slow` is now the node just before the one to remove. Set `slow.next = slow.next.next`.
6. Return `dummy.next`, which is the (possibly new) head.

## Example Walkthrough

Input: `head = [1, 2, 3, 4, 5]`, `n = 2`

List with dummy: `D -> 1 -> 2 -> 3 -> 4 -> 5`

- Start: `fast = D`, `slow = D`.
- Advance `fast` by 3 steps: `fast` is at node `3`.
- Move both until `fast` is `None`:

| fast | slow |
|------|------|
| 4 | 1 |
| 5 | 2 |
| None | 3 |

- `slow` is at node `3`, so `slow.next = slow.next.next` links `3` directly to `5`, removing `4`.
- Output: `[1, 2, 3, 5]`.

## Complexity

- **Time:** O(L), where `L` is the length of the list. The list is traversed once.
- **Space:** O(1). Only the dummy node and two pointers are used.
