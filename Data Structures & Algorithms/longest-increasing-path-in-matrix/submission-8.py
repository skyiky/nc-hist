from collections import deque
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        return self.longestIncreasingPath_TopologicalSort(matrix)

    def longestIncreasingPathTD(self, matrix: List[List[int]]) -> int:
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

    def longestIncreasingPath_TopologicalSort(self, matrix: List[int[int]]) -> int:
        if not matrix or not matrix[0]: return 0

        rows, cols = len(matrix), len(matrix[0])
        indegree = [[0] * cols for _ in range(rows)]
        dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))

        for r in range(rows): # 1. Count incoming edges: directed edge (r, c) -> (nr, nc) if smaller -> larger
            for c in range(cols):
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                        indegree[nr][nc] += 1
        
        q = deque( # 2. Start BFS with all local minima (in-degree == 0)
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if indegree[r][c] == 0
        )

        length = 0 # 3. Process one wave (topological layer) at a time
        while q: 
            length += 1
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                        indegree[nr][nc] -= 1
                        if indegree[nr][nc] == 0:
                            q.append((nr, nc))

        return length










