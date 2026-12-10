import heapq 
from collections import defaultdict

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, w in flights:
            adj[u].append((v, w))

        min_flight = [float('inf')] * n # "visited" set in djikstra

        pq = [(0, src, 0)] # (curr_cost, u, flights_taken)
        while pq:
            curr_cost, u, taken = heapq.heappop(pq)

            if u == dst: # termination condition
                return curr_cost
            
            if taken > k or taken >= min_flight[u]:
                continue

            min_flight[u] = taken

            for v, w in adj[u]:
                heapq.heappush(pq, (curr_cost+w, v, taken+1))

        return -1
