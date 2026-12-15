class Solution:
    def minTrioDegree(self, n: int, edges: List[List[int]]) -> int:
        graph = [set() for _ in range(n + 1)]
        degree = [0] * (n + 1)
        for u, v in edges:
            graph[u].add(v)
            graph[v].add(u)
            degree[u] += 1
            degree[v] += 1
        ans = float('inf')
        for u in range(1, n + 1):
            for v in graph[u]:
                if v > u:
                    for w in graph[u].intersection(graph[v]):
                        if w > v:
                            ans = min(
                                ans,
                                degree[u] + degree[v] + degree[w] - 6
                            )
        return ans if ans != float('inf') else -1