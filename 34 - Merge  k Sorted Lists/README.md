# 34 - Merge k Sorted Lists

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

You are given an array `lists` of `k` singly linked lists, each sorted in ascending order. Merge all of them into one sorted linked list and return its head.

## Approach

**Min-heap (priority queue) over the current head of each list.** The smallest remaining node overall must be the smallest among the `k` current heads. A heap gives that node in O(log k). After taking it, push its successor from the same list, so the heap never holds more than one node per list.

## Step-by-Step Logic

1. Create an empty `heap`.
2. For each list `i` with a non-empty head, push the tuple `(head.val, i, head)`.
   - The list index `i` is the tie-breaker. When two values are equal, Python compares `i` next and never has to compare two `ListNode` objects, which would raise an error.
3. Create a `dummy` node and a `curr` pointer to it, to avoid special-casing the head of the result.
4. While the heap is not empty:
   1. Pop the smallest `(val, i, node)`.
   2. Link it: `curr.next = node`, then `curr = curr.next`.
   3. If `node.next` exists, push `(node.next.val, i, node.next)`.
5. Return `dummy.next`.

Existing nodes are re-linked, so no new nodes are created apart from `dummy`.

## Example Walkthrough

Input: `lists = [[1,4,5], [1,3,4], [2,6]]`

Initial heap (value, list index): `(1,0) (1,1) (2,2)`

| Step | Pop | Push | Result so far |
|------|-----|------|---------------|
| 1 | (1, list 0) | 4 from list 0 | 1 |
| 2 | (1, list 1) | 3 from list 1 | 1→1 |
| 3 | (2, list 2) | 6 from list 2 | 1→1→2 |
| 4 | (3, list 1) | 4 from list 1 | 1→1→2→3 |
| 5 | (4, list 0) | 5 from list 0 | …→4 |
| 6 | (4, list 1) | nothing (list 1 ended) | …→4→4 |
| 7 | (5, list 0) | nothing | …→5 |
| 8 | (6, list 2) | nothing | …→6 |

Step 5 pops list 0's `4` before list 1's `4` because of the index tie-breaker.

Output: `1→1→2→3→4→4→5→6`

## Complexity

Let `N` be the total number of nodes across all lists and `k` the number of lists.

- **Time:** O(N log k). Each of the `N` nodes is pushed and popped once, and each heap operation costs O(log k).
- **Space:** O(k) for the heap, which holds at most one node per list. The merged list reuses the input nodes.
