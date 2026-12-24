import heapq
class Solution:
    def minCost(self, maxTime: int, edges: List[List[int]], passingFees: List[int]) -> int:
        n = len(passingFees)
        graph = [[] for _ in range(n)]
        for u, v, t in edges:
            graph[u].append((v, t))
            graph[v].append((u, t))
        INF = float('inf')
        dist = [[INF] * (maxTime + 1) for _ in range(n)]
        dist[0][0] = passingFees[0]
        heap = [(passingFees[0], 0, 0)]
        while heap:
            cost, time, node = heapq.heappop(heap)
            if node == n - 1:
                return cost
            if cost > dist[node][time]:
                continue
            for nxt, travel in graph[node]:
                new_time = time + travel
                if new_time <= maxTime:
                    new_cost = cost + passingFees[nxt]
                    if new_cost < dist[nxt][new_time]:
                        dist[nxt][new_time] = new_cost
                        heapq.heappush(heap, (new_cost, new_time, nxt))
        return -1