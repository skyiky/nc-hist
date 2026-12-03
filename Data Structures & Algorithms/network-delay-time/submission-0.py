import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # 1. Build adjacency list u -> [(v, weight), ...]
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))

        # 2. Min-heap of (totalTimeFromK, node)
        minHeap = [(0, k)]
        visited = {} # node -> shortestTimeFromK

        while minHeap:
            time, node = heapq.heappop(minHeap)
            
            if node in visited:
                continue
            
            visited[node] = time

            if len(visited) == n:
                return time
            
            for neighbor, weight in adj[node]:
                if neighbor not in visited:
                    heapq.heappush(
                        minHeap,
                        (time + weight, neighbor))

        return -1
            
