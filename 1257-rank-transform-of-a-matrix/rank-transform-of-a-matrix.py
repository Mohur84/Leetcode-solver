class Solution:
    def matrixRankTransform(self, matrix: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict
        m, n = len(matrix), len(matrix[0])
        positions = defaultdict(list)
        for i in range(m):
            for j in range(n):
                positions[matrix[i][j]].append((i, j))
        row_rank = [0] * m
        col_rank = [0] * n
        result = [[0] * n for _ in range(m)]
        for value in sorted(positions):
            cells = positions[value]
            parent = {}
            def find(x):
                if parent[x] != x:
                    parent[x] = find(parent[x])
                return parent[x]
            def union(a, b):
                parent.setdefault(a, a)
                parent.setdefault(b, b)
                parent[find(a)] = find(b)
            for i, j in cells:
                union(i, j + m)
            groups = defaultdict(list)
            for i, j in cells:
                root = find(i)
                groups[root].append((i, j))
            updates = []
            for group in groups.values():
                rank = 1 + max(
                    max(row_rank[i], col_rank[j])
                    for i, j in group
                )
                for i, j in group:
                    result[i][j] = rank
                    updates.append((i, j, rank))
            for i, j, rank in updates:
                row_rank[i] = max(row_rank[i], rank)
                col_rank[j] = max(col_rank[j], rank)
        return result