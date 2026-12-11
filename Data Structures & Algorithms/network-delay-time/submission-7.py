import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Build adjacency list: u -> [(v, w), ...]
        # Think of each edge weight w as w normal 1-tick BFS steps.
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        dist = [float("inf")] * (n + 1)
        dist[k] = 0 # dist[v] = earliest signal arrival tick currently scheduled for node v

        visited = set() # Nodes the wave has already arrived at (finalized)

        pq = [(0, k)] # Scheduled arrivals: (arrival_tick, node)

        while pq: # Min-heap fast-forwards the clock straight to the next arrival
            d, u = heapq.heappop(pq) # Fastfwd the clock to the earliest scheduled arrival

            if u in visited: # Slower wave arriving late, signal already reached u earlier, ignore it
                continue

            visited.add(u) # First arrival at u, Lock u in (d == dist[u] is the true shortest time)

            for v, w in graph[u]: # Launch new waves from u down each outgoing edge
                new_dist = d + w  # tick when this new wave will arrive at v

                # Schedule this wave only if it beats the earliest wave already headed to v
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    heapq.heappush(pq, (new_dist, v))

        # Answer is when the last node (1..n) receives the signal; -1 if any was never reached
        max_dist = max(dist[1:])
        return -1 if max_dist == float("inf") else max_dist



