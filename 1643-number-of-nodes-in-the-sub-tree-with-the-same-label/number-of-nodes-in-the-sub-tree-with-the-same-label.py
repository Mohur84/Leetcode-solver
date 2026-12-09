from collections import Counter
class Solution:
    def countSubTrees(self, n: int, edges: List[List[int]], labels: str) -> List[int]:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        result = [0] * n
        def dfs(node, parent):
            count = Counter()
            count[labels[node]] = 1
            for child in graph[node]:
                if child == parent:
                    continue
                child_count = dfs(child, node)
                count.update(child_count)
            result[node] = count[labels[node]]
            return count
        dfs(0, -1)
        return result