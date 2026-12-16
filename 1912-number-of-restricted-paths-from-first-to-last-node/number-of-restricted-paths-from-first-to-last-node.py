class Solution:
    def countRestrictedPaths(self, n: int, edges: list[list[int]]) -> int:
        MOD=10**9+7
        graph=defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        dist=[float('inf')]*(n+1)
        dist[n]=0
        heap=[(0, n)]
        while heap:
            d, node=heapq.heappop(heap)
            if d>dist[node]:
                continue
            for neighbor, weight in graph[node]:
                new_dist=d+weight
                if new_dist<dist[neighbor]:
                    dist[neighbor]=new_dist
                    heapq.heappush(heap, (new_dist, neighbor))
        memo={}
        def dfs(node):
            if node==n:
                return 1
            if node in memo:
                return memo[node]
            ways=0
            for neighbor, _ in graph[node]:
                if dist[neighbor]<dist[node]:
                    ways=(ways+dfs(neighbor))%MOD
            memo[node]=ways
            return ways
        return dfs(1)