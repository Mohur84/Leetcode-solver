class Solution:
    def minTime(self, n: int, edges: List[List[int]], hasApple: List[bool]) -> int:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        def dfs(node, parent):
            total = 0
            for child in graph[node]:
                if child == parent:
                    continue
                cost = dfs(child, node)
                if cost > 0 or hasApple[child]:
                    total += cost + 2
            return total
        return dfs(0, -1)