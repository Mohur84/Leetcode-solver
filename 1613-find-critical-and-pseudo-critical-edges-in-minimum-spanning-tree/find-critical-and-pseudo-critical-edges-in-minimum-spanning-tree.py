class Solution:
    def findCriticalAndPseudoCriticalEdges(
        self, n: int, edges: List[List[int]]
    ) -> List[List[int]]:
        new_edges = [(w, u, v, i) for i, (u, v, w) in enumerate(edges)]
        new_edges.sort()
        def kruskal(skip=-1, force=-1):
            parent = list(range(n))
            rank = [0] * n
            weight = 0
            count = 0
            def find(x):
                if parent[x] != x:
                    parent[x] = find(parent[x])
                return parent[x]
            def union(x, y):
                rx, ry = find(x), find(y)
                if rx == ry:
                    return False
                if rank[rx] < rank[ry]:
                    rx, ry = ry, rx
                parent[ry] = rx
                if rank[rx] == rank[ry]:
                    rank[rx] += 1
                return True
            if force != -1:
                for w, u, v, idx in new_edges:
                    if idx == force:
                        union(u, v)
                        weight += w
                        count += 1
                        break
            for w, u, v, idx in new_edges:
                if idx == skip or idx == force:
                    continue
                if union(u, v):
                    weight += w
                    count += 1
            return weight if count == n - 1 else float('inf')
        mst_weight = kruskal()
        critical = []
        pseudo_critical = []
        for _, _, _, i in new_edges:
            if kruskal(skip=i) > mst_weight:
                critical.append(i)
            elif kruskal(force=i) == mst_weight:
                pseudo_critical.append(i)
        return [critical, pseudo_critical]