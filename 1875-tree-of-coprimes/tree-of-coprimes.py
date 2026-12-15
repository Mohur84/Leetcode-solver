from collections import defaultdict
from math import gcd
class Solution:
    def getCoprimes(self, nums: List[int], edges: List[List[int]]) -> List[int]:
        n = len(nums)
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        coprime = [
            [gcd(i, j) == 1 for j in range(51)]
            for i in range(51)
        ]
        ancestors = [[] for _ in range(51)]
        result = [-1] * n
        def dfs(node, parent, depth):
            value = nums[node]
            best_depth = -1
            for v in range(1, 51):
                if coprime[value][v] and ancestors[v]:
                    d, idx = ancestors[v][-1]
                    if d > best_depth:
                        best_depth = d
                        result[node] = idx
            ancestors[value].append((depth, node))
            for neighbor in graph[node]:
                if neighbor != parent:
                    dfs(neighbor, node, depth + 1)
            ancestors[value].pop()
        dfs(0, -1, 0)
        return result