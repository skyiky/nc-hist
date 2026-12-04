import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # { u: [(v1, t1), (v2, t2)], ... }
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        dist = [float('inf') for _ in range(n+1)] # 1-indexed
        dist[k] = 0

        visited = set()

        pq = [(dist[k], k)] # (distance_from_k_to_node, node)
        while pq:
            _, u = heapq.heappop(pq)

            if u in visited:
                continue
            visited.add(u)

            for v, w in graph[u]:
                if dist[v] > dist[u] + w:
                    dist[v] = dist[u] + w
                    heapq.heappush(pq, (dist[v], v))
        
        max_dist = max(dist[1:])
        return -1 if max_dist == float('inf') else max_dist