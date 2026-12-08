import heapq
from collections import defaultdict
class Solution:
    # minimum amount of TIME it takes to reach bottom right tile
    def swimInWater(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        n = rows

        visited = set()

        dist = [[float('inf')] * n for _ in range(n)]
        dist[0][0] = grid[0][0]

        pq = [(dist[0][0], 0, 0)]
        while pq:
            score, r, c = heapq.heappop(pq)

            if (r, c) in visited:
                continue
            visited.add((r, c))

            if r == n-1 and c == n-1:
                return score

            for dr, dc in ((-1, 0,), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < rows and
                    0 <= nc < cols
                ):
                    new_score = max(score, grid[nr][nc])
                    if new_score < dist[nr][nc]:
                        dist[nr][nc] = new_score
                        heapq.heappush(pq, (dist[nr][nc], nr, nc))
        
        return 0





