class Solution:
    def countSubgraphsForEachDiameter(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            u -= 1
            v -= 1
            graph[u].append(v)
            graph[v].append(u)
        ans = [0] * (n - 1)
        for mask in range(1, 1 << n):
            if mask & (mask - 1) == 0:
                continue
            start = (mask & -mask).bit_length() - 1
            visited = {start}
            stack = [start]
            while stack:
                node = stack.pop()
                for nei in graph[node]:
                    if (mask >> nei) & 1 and nei not in visited:
                        visited.add(nei)
                        stack.append(nei)
            if len(visited) != mask.bit_count():
                continue
            def farthest(src):
                dist = [-1] * n
                dist[src] = 0
                queue = [src]
                for node in queue:
                    for nei in graph[node]:
                        if (mask >> nei) & 1 and dist[nei] == -1:
                            dist[nei] = dist[node] + 1
                            queue.append(nei)
                return max(dist)
            diameter = farthest(farthest_node := start)
            endpoint = max(
                (i for i in range(n) if (mask >> i) & 1),
                key=lambda i: self._distance(graph, mask, i)
            )
            diameter = self._distance(graph, mask, endpoint)
            ans[diameter - 1] += 1
        return ans
    def _distance(self, graph, mask, src):
        dist = [-1] * len(graph)
        dist[src] = 0
        queue = [src]
        for node in queue:
            for nei in graph[node]:
                if (mask >> nei) & 1 and dist[nei] == -1:
                    dist[nei] = dist[node] + 1
                    queue.append(nei)
        return max(dist)