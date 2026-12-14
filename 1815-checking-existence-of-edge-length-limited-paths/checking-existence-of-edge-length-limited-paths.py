class Solution:
    def distanceLimitedPathsExist(self, n: int, edgeList: List[List[int]], queries: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        rank = [0] * n
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1
        edgeList.sort(key=lambda x: x[2])
        indexed_queries = sorted(
            [(limit, p, q, i) for i, (p, q, limit) in enumerate(queries)]
        )
        result = [False] * len(queries)
        j = 0
        for limit, p, q, idx in indexed_queries:
            while j < len(edgeList) and edgeList[j][2] < limit:
                u, v, _ = edgeList[j]
                union(u, v)
                j += 1
            result[idx] = find(p) == find(q)
        return result