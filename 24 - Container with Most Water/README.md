# 24 - Container with Most Water

> This README was written by an AI assistant (Claude) based on the existing `Solution.py`.

## Problem Description

Given an integer array `height` of length `n`, where `height[i]` is the height of a vertical line drawn at position `i`, choose two lines that, together with the x-axis, form a container holding the most water. Return the maximum amount of water a container can store. The container cannot be slanted.

## Approach

**Two pointers** starting at both ends of the array. The water held between lines `left` and `right` is:

```
(right - left) * min(height[left], height[right])
```

Starting with the widest container, the solution moves inward. Moving the pointer at the *taller* line can never help, because the width shrinks and the height is still capped by the shorter line. So it always moves the pointer at the *shorter* line, hoping to find a taller one.

## Step-by-Step Logic

1. Set `left = 0`, `right = len(height) - 1`, `max_water = 0`.
2. While `left < right`:
   - `width = right - left`
   - `current_height = min(height[left], height[right])`
   - `current_water = width * current_height`; update `max_water` if larger.
   - If `height[left] < height[right]`, do `left += 1`; otherwise do `right -= 1`.
3. Return `max_water`.

## Example Walkthrough

Input: `height = [1, 8, 6, 2, 5, 4, 8, 3, 7]`

| left | right | width | min height | water | max_water | move |
|------|-------|-------|-----------|-------|-----------|------|
| 0 | 8 | 8 | 1 | 8 | 8 | left (1 < 7) |
| 1 | 8 | 7 | 7 | 49 | 49 | right (8 >= 7) |
| 1 | 7 | 6 | 3 | 18 | 49 | right |
| 1 | 6 | 5 | 8 | 40 | 49 | right (equal, so right) |
| 1 | 5 | 4 | 4 | 16 | 49 | right |
| 1 | 4 | 3 | 5 | 15 | 49 | right |
| 1 | 3 | 2 | 2 | 4 | 49 | right |
| 1 | 2 | 1 | 6 | 6 | 49 | right |

Then `left == right` and the loop ends. Output: `49`

## Complexity

- **Time:** O(n). Each iteration moves one pointer inward, so there are at most n - 1 iterations.
- **Space:** O(1). Only a few integer variables are used.
