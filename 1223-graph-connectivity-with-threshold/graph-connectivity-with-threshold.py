class Solution:
    def areConnected(self, n: int, threshold: int, queries: List[List[int]]) -> List[bool]:
        parent = list(range(n + 1))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(a, b):
            pa, pb = find(a), find(b)
            if pa != pb:
                parent[pa] = pb
        for d in range(threshold + 1, n + 1):
            for multiple in range(2 * d, n + 1, d):
                union(d, multiple)
        return [find(u) == find(v) for u, v in queries]