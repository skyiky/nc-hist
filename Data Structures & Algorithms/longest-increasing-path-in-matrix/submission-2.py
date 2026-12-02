class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])

        memo = {}
        
        # returns the longest increasing path starting from matrix[r][c]
        def dfs(r: int, c: int) -> int:
            if (r, c) in memo:
                return memo[(r, c)]
            
            result = 1
            for dr, dc in ((-1,0), (1,0), (0,-1), (0,1)):
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]):
                    result = max(result, 1 + dfs(nr, nc)) # only recurse on valid moves
            memo[(r, c)] = result
            return memo[(r, c)]

        result = 1
        for r in range(rows):
            for c in range(cols):
                result = max(result, dfs(r, c))
        print(memo)
        return result