class Solution(object):
    def generateMatrix(self, n):
        """
        :type n: int
        :rtype: List[List[int]]
        """
        matrix = [[0] * n for _ in range(n)]
        r, c = 0, 0
        dr, dc = 0, 1  

        for num in range(1, n * n + 1):
            matrix[r][c] = num
            
            if matrix[(r + dr) % n][(c + dc) % n] != 0:
                dr, dc = dc, -dr
                
            r += dr
            c += dc

        return matrix
