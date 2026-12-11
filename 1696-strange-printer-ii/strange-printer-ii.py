class Solution:
    def isPrintable(self, targetGrid: List[List[int]]) -> bool:
        m, n = len(targetGrid), len(targetGrid[0])
        bounds = {}
        for i in range(m):
            for j in range(n):
                color = targetGrid[i][j]
                if color not in bounds:
                    bounds[color] = [i, i, j, j]
                else:
                    bounds[color][0] = min(bounds[color][0], i)
                    bounds[color][1] = max(bounds[color][1], i)
                    bounds[color][2] = min(bounds[color][2], j)
                    bounds[color][3] = max(bounds[color][3], j)
        graph = {color: set() for color in bounds}
        for color, (r1, r2, c1, c2) in bounds.items():
            for i in range(r1, r2 + 1):
                for j in range(c1, c2 + 1):
                    other = targetGrid[i][j]
                    if other != color:
                        graph[color].add(other)
        visited = set()
        path = set()
        def dfs(color):
            if color in path:
                return False
            if color in visited:
                return True
            path.add(color)
            for nxt in graph[color]:
                if not dfs(nxt):
                    return False
            path.remove(color)
            visited.add(color)
            return True
        return all(dfs(color) for color in graph)