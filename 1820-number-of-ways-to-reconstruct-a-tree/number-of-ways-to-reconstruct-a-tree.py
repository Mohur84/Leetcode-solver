class Solution:
    def checkWays(self, pairs: List[List[int]]) -> int:
        from collections import defaultdict
        graph = defaultdict(set)
        for x, y in pairs:
            graph[x].add(y)
            graph[y].add(x)
        nodes = list(graph)
        root = None
        for node in nodes:
            if len(graph[node]) == len(nodes) - 1:
                root = node
                break
        if root is None:
            return 0
        result = 1
        for node in nodes:
            if node == root:
                continue
            parent = None
            parent_degree = float('inf')
            for candidate in graph[node]:
                if len(graph[candidate]) >= len(graph[node]) and len(graph[candidate]) < parent_degree:
                    parent = candidate
                    parent_degree = len(graph[candidate])
            if parent is None:
                return 0
            for neighbor in graph[node]:
                if neighbor != parent and neighbor not in graph[parent]:
                    return 0
            if parent_degree == len(graph[node]):
                result = 2
        return result