class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        rows = len(matrix)
        cols = len(matrix[0])

        # memo = {}
        memo = [[0] * cols for _ in range(rows)] # 2D list skips (r, c) tuple hashing and runs noticeably faster in python
        
        # returns the longest increasing path starting from matrix[r][c]
        def dfs(r: int, c: int) -> int:
            if memo[r][c]:
                return memo[r][c]
            
            res = 1
            for dr, dc in ((-1,0), (1,0), (0,-1), (0,1)):
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]):
                    res = max(res, 1 + dfs(nr, nc)) # only recurse on valid moves
            memo[r][c] = res
            return memo[r][c]

        result = 1
        for r in range(rows):
            for c in range(cols):
                result = max(result, dfs(r, c))
        return result