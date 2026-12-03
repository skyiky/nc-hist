import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        dist = [float("inf")] * (n + 1) # Do not need dist for correctness, added to prune useless heap pushes
        dist[k] = 0
        visited = set()   
        pq = [(0, k)] # priority queue of (distance, vertex)

        while pq: # pq alone controls the order vertices get settled — always smallest total distance d from k first.
            _, u = heapq.heappop(pq)
            
            if u in visited:
                continue
            visited.add(u)
            
            for v, w in graph[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))

        max_dist = max(dist[1:])
        return -1 if max_dist == float('inf') else max_dist
                


