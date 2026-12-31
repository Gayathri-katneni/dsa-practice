# 36 - Reverse Nodes in K-Group

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given the head of a singly linked list and an integer `k`, reverse the nodes of the list `k` at a time and return the modified list. If the number of remaining nodes at the end is fewer than `k`, those nodes are left as they are. Only the node links may be changed, not the node values.

## Approach

**Reverse each full group of `k` nodes in place, using a dummy head and a pointer to the node just before each group.**

- A dummy node placed before `head` means the first group needs no special case.
- For each group, the code first checks that `k` nodes really exist. If not, it stops and leaves the tail untouched.
- Reversal is a standard three-pointer reversal, except `prev` starts at the node *after* the group. As the group is reversed, its last node ends up pointing at the rest of the list, so no separate reconnect is needed on that side.

## Step-by-Step Logic

1. Create `dummy` with `dummy.next = head`, and set `group_prev = dummy`.
2. Loop:
   1. Set `kth = group_prev` and move it forward `k` times. If it becomes `None` at any step, there are fewer than `k` nodes left, so exit the loop.
   2. Save `group_next = kth.next`, the first node after the group.
   3. Set `prev = group_next` and `curr = group_prev.next` (the first node of the group).
   4. While `curr != group_next`: save `tmp = curr.next`, set `curr.next = prev`, then `prev = curr` and `curr = tmp`.
   5. The old first node of the group is now its last node. Save it as `tmp = group_prev.next`, set `group_prev.next = kth` (the new first node), and set `group_prev = tmp` for the next round.
3. Return `dummy.next`.

## Example Walkthrough

Input: `head = 1 -> 2 -> 3 -> 4 -> 5`, `k = 2`

1. Group `1, 2`: `kth` is node `2` and `group_next` is node `3`. Reversing with `prev = 3` makes `2 -> 1 -> 3`. `dummy.next` becomes `2`, and `group_prev` becomes node `1`. The list is `2 -> 1 -> 3 -> 4 -> 5`.
2. Group `3, 4`: starting from node `1`, `kth` is node `4` and `group_next` is node `5`. Reversing gives `4 -> 3 -> 5`, and node `1` now points to `4`. `group_prev` becomes node `3`. The list is `2 -> 1 -> 4 -> 3 -> 5`.
3. Moving `kth` from node `3`: one step reaches node `5`, the next step reaches `None`, so the loop exits. Node `5` stays as it is.

Result: `2 -> 1 -> 4 -> 3 -> 5`.

## Complexity

- **Time:** O(n). The `k`-step check and the reversal visit each node a constant number of times.
- **Space:** O(1). Only a fixed number of pointers and one dummy node are used, and the links are changed in place.
