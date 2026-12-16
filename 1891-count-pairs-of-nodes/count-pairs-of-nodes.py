from collections import Counter
class Solution:
    def countPairs(self, n: int, edges: List[List[int]], queries: List[int]) -> List[int]:
        degree = [0] * (n + 1)
        shared = Counter()
        for u, v in edges:
            degree[u] += 1
            degree[v] += 1
            if u > v:
                u, v = v, u
            shared[(u, v)] += 1
        sorted_degree = sorted(degree[1:])
        result = []
        for q in queries:
            left, right = 0, n - 1
            count = 0
            while left < right:
                if sorted_degree[left] + sorted_degree[right] > q:
                    count += right - left
                    right -= 1
                else:
                    left += 1
            for (u, v), common in shared.items():
                if degree[u] + degree[v] > q >= degree[u] + degree[v] - common:
                    count -= 1
            result.append(count)
        return result