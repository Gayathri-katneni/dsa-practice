class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        ans = []
        r0, r1, c0, c1 = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
        while r0 <= r1 and c0 <= c1:
            ans += matrix[r0][c0:c1+1] + [matrix[r][c1] for r in range(r0+1, r1+1)] + (matrix[r1][c0:c1][::-1] if r0 < r1 else []) + ([matrix[r][c0] for r in range(r1-1, r0, -1)] if c0 < c1 else [])
            r0, r1, c0, c1 = r0 + 1, r1 - 1, c0 + 1, c1 - 1
        return ans
